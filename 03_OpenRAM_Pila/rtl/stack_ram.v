`timescale 1ns/1ps

module stack_ram (
    input wire clk,
    input wire en,
    input wire [31:0] addr,
    input wire [31:0] wdata,
    input wire [3:0] wmask,
    output wire [31:0] rdata,
    output wire hit
);

    localparam [31:0] BASE_ADDR = 32'h00030000;

    wire [32:0] ram_out;
    wire selected;

    // Seleccion de los 128 bytes de memoria
    assign hit = (addr[31:7] == BASE_ADDR[31:7]);

    assign selected = en & hit;

    // Instancia de la macro OpenRAM
    sky130_sram_stack_32x32 sram (
        .clk0(clk),
        .csb0(!selected),
        .web0(!(selected && (|wmask))),
        .wmask0(wmask),
        .spare_wen0(1'b0),
        .addr0(addr[6:2]),
        .din0({1'b0, wdata}),
        .dout0(ram_out)
    );

    assign rdata = ram_out[31:0];

endmodule
