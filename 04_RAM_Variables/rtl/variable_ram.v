`timescale 1ns/1ps

module variable_ram (
    input wire clk,
    input wire en,
    input wire [31:0] addr,
    input wire [31:0] wdata,
    input wire [3:0] wmask,
    output wire [31:0] rdata,
    output wire hit
);

    localparam [31:0] BASE_ADDR = 32'h00020000;

    wire [32:0] ram_out;
    wire selected;

    // Region de memoria de 64 bytes
    assign hit = (addr[31:6] == BASE_ADDR[31:6]);

    assign selected = en & hit;

    // Instancia de la macro OpenRAM
    sky130_sram_miniram_32x32 sram (
        .clk0(clk),
        .csb0(!selected),
        .web0(!(selected && (|wmask))),
        .wmask0(wmask),
        .spare_wen0(1'b0),
        .addr0({1'b0, addr[5:2]}),
        .din0({1'b0, wdata}),
        .dout0(ram_out)
    );

    assign rdata = ram_out[31:0];

endmodule
