`timescale 1ns/1ps

module soc_flash (
    input wire clk,
    input wire reset,

    output wire flash_clk,
    output wire flash_cs_n,
    output wire flash_mosi,
    input wire flash_miso,

    output reg [31:0] status
);

    wire [31:0] mem_addr;
    wire [31:0] mem_wdata;
    wire [3:0] mem_wmask;
    wire mem_rstrb;

    wire [31:0] mem_rdata;
    wire mem_rbusy;
    wire mem_wbusy;

    wire flash_busy;
    wire [31:0] flash_data;

    wire flash_hit =
        mem_addr[31:16] == 16'h0000;

    wire flash_req =
        reset && flash_hit && mem_rstrb;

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

    MappedSPIFlash FLASH (
        .clk(clk),
        .reset(reset),
        .rstrb(flash_req),
        .word_address(mem_addr[21:2]),
        .rdata(flash_data),
        .rbusy(flash_busy),
        .CLK(flash_clk),
        .CS_N(flash_cs_n),
        .MOSI(flash_mosi),
        .MISO(flash_miso)
    );

    assign mem_rbusy = flash_busy || flash_req;

    assign mem_wbusy = 1'b0;

    assign mem_rdata =
        flash_hit ? flash_data : 32'd0;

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
