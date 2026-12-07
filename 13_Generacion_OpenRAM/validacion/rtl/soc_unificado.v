`timescale 1ns/1ps

module soc_unificado (
    input wire clk,
    input wire reset,
    input wire irq,

    output wire spi_clk,
    output wire cs_flash_n,
    output wire cs_ram_n,

    output wire spi_mosi,
    input wire spi_miso,

    output reg [31:0] status
);

    wire [31:0] mem_addr;
    wire [31:0] mem_wdata;
    wire [3:0] mem_wmask;
    wire mem_rstrb;

    reg [31:0] mem_rdata;

    wire mem_rbusy;
    wire mem_wbusy;

    wire [31:0] stack_data;
    wire [31:0] variable_data;
    wire [31:0] spi_data;

    wire stack_hit;
    wire variable_hit;

    wire wr = |mem_wmask;

    wire flash_hit =
        mem_addr[31:16] == 16'h0000;

    wire spiram_hit =
        mem_addr[31:16] == 16'h0001;

    wire spi_rd =
        reset && mem_rstrb &&
        (flash_hit || spiram_hit);

    wire spi_wr =
        reset && spiram_hit &&
        (mem_wmask == 4'b1111);

    wire spi_busy;

    reg read_pending;
    reg read_stack;
    reg [31:0] ram_data;

    FemtoRV32 CPU (
        .irq(irq),
        .clk(clk),
        .reset(reset),
        .mem_addr(mem_addr),
        .mem_wdata(mem_wdata),
        .mem_wmask(mem_wmask),
        .mem_rdata(mem_rdata),
        .mem_rstrb(mem_rstrb),
        .mem_rbusy(mem_rbusy),
        .mem_wbusy(mem_wbusy)
    );

    MappedSPIBus #(
        .HALF_CYCLES(5),
        .RAM_WREN(1)
    ) SPI (
        .clk(clk),
        .reset(reset),
        .req(spi_rd || spi_wr),
        .select_ram(spiram_hit),
        .wr(spi_wr),
        .address({8'd0, mem_addr[15:0]}),
        .wdata(mem_wdata),
        .rdata(spi_data),
        .busy(spi_busy),
        .CLK(spi_clk),
        .CS_FLASH_N(cs_flash_n),
        .CS_RAM_N(cs_ram_n),
        .MOSI(spi_mosi),
        .MISO(spi_miso)
    );

    stack_ram pila (
        .clk(clk),
        .en(reset && (mem_rstrb || wr)),
        .addr(mem_addr),
        .wdata(mem_wdata),
        .wmask(mem_wmask),
        .rdata(stack_data),
        .hit(stack_hit)
    );

    variable_ram variables (
        .clk(clk),
        .en(reset && (mem_rstrb || wr)),
        .addr(mem_addr),
        .wdata(mem_wdata),
        .wmask(mem_wmask),
        .rdata(variable_data),
        .hit(variable_hit)
    );

    always @(posedge clk) begin

        if (!reset) begin

            read_pending <= 0;
            read_stack <= 0;
            ram_data <= 0;

        end else if (read_pending) begin

            ram_data <= read_stack ?
                        stack_data : variable_data;

            read_pending <= 0;

        end else if (
            mem_rstrb &&
            (stack_hit || variable_hit)
        ) begin

            read_pending <= 1;
            read_stack <= stack_hit;

        end

    end

    assign mem_rbusy =
        read_pending || spi_busy || spi_rd;

    assign mem_wbusy =
        spi_busy || spi_wr ||
        ((stack_hit || variable_hit) && wr);

    always @(*) begin

        if (stack_hit || variable_hit)
            mem_rdata = ram_data;

        else if (flash_hit || spiram_hit)
            mem_rdata = spi_data;

        else
            mem_rdata = 0;

    end

    always @(posedge clk) begin

        if (!reset)
            status <= 0;

        else if (
            mem_addr == 32'h00400000 &&
            mem_wmask == 4'b1111
        )
            status <= mem_wdata;

    end

endmodule
