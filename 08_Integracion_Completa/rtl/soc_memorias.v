`timescale 1ns/1ps

module soc_memorias (
    input wire clk,
    input wire reset,
    output reg [31:0] status,
    output wire spi_clk,
    output wire spi_cs_n,
    output wire spi_mosi,
    input wire spi_miso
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

    wire stack_hit;
    wire variable_hit;

    wire wr = |mem_wmask;

    wire spi_hit =
        mem_addr[31:16] == 16'h0001;

    wire spi_rd =
        reset && spi_hit && mem_rstrb;

    wire spi_wr =
        reset && spi_hit &&
        (mem_wmask == 4'b1111);

    wire [31:0] spi_data;

    wire spi_rbusy;
    wire spi_wbusy;

    MappedSPIRAM memoria_spi (
        .clk(clk),
        .reset(reset),
        .rd(spi_rd),
        .wr(spi_wr),
        .word_address(mem_addr[15:0]),
        .wdata(mem_wdata),
        .rdata(spi_data),
        .rbusy(spi_rbusy),
        .wbusy(spi_wbusy),
        .CLK(spi_clk),
        .CS_N(spi_cs_n),
        .MOSI(spi_mosi),
        .MISO(spi_miso)
    );

    reg read_pending;
    reg read_stack;
    reg [31:0] ram_data;

    // Memoria de instrucciones para simulacion
    reg [31:0] rom [0:255];

    initial begin
        $readmemh("../firmware/program.hex", rom);
    end

    // Procesador original
    FemtoRV32 CPU (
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

    // Memoria de pila
    stack_ram pila (
        .clk(clk),
        .en(reset && (mem_rstrb || wr)),
        .addr(mem_addr),
        .wdata(mem_wdata),
        .wmask(mem_wmask),
        .rdata(stack_data),
        .hit(stack_hit)
    );

    // Memoria para variables
    variable_ram variables (
        .clk(clk),
        .en(reset && (mem_rstrb || wr)),
        .addr(mem_addr),
        .wdata(mem_wdata),
        .wmask(mem_wmask),
        .rdata(variable_data),
        .hit(variable_hit)
    );

    // Control de tiempos de lectura
    always @(posedge clk) begin
        if (!reset) begin
            read_pending <= 0;
            read_stack <= 0;
            ram_data <= 0;
        end
        else if (read_pending) begin
            ram_data <= read_stack ?
                        stack_data : variable_data;
            read_pending <= 0;
        end
        else if (mem_rstrb &&
                (stack_hit || variable_hit)) begin
            read_pending <= 1;
            read_stack <= stack_hit;
        end
    end

    assign mem_rbusy =
        read_pending || spi_rbusy || spi_rd;

    assign mem_wbusy =
        ((stack_hit || variable_hit) && wr)
        || spi_wbusy || spi_wr;

    // Multiplexor de lectura
    always @(*) begin
        if (stack_hit || variable_hit)
            mem_rdata = ram_data;
        else if (spi_hit)
            mem_rdata = spi_data;
        else if (mem_addr[31:10] == 0)
            mem_rdata = rom[mem_addr[9:2]];
        else
            mem_rdata = 0;
    end

    // Registro de resultado del firmware
    always @(posedge clk) begin
        if (!reset)
            status <= 0;
        else if (mem_addr == 32'h00400000 && wr)
            status <= mem_wdata;
    end

endmodule
