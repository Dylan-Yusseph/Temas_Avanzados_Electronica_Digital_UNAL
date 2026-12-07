// Adaptacion del controlador MappedSPIRAM de femto_UN.
// Control de transacciones SPI sincronizado con el reloj del sistema.
// SPI modo 0, transferencia MSB primero.

`timescale 1ns/1ps

module MappedSPIRAM #(
    parameter divisor = 10
)(
    input wire clk,
    input wire reset,
    input wire rd,
    input wire wr,

    input wire [15:0] word_address,
    input wire [31:0] wdata,

    output wire [31:0] rdata,
    output reg rbusy,
    output reg wbusy,

    output reg CLK,
    output reg CS_N,
    output wire MOSI,
    input wire MISO
);

    localparam HALF = divisor / 2;

    reg active;
    reg reading;

    reg [31:0] counter;
    reg [6:0] bit_count;

    reg [63:0] tx_data;
    reg [31:0] rx_data;

    assign MOSI = tx_data[63];
    assign rdata = rx_data;

    always @(posedge clk) begin

        if (!reset) begin

            active <= 0;
            reading <= 0;

            counter <= 0;
            bit_count <= 0;

            tx_data <= 0;
            rx_data <= 0;

            CLK <= 0;
            CS_N <= 1;

            rbusy <= 0;
            wbusy <= 0;

        end else if (!active) begin

            CLK <= 0;
            CS_N <= 1;

            counter <= 0;
            bit_count <= 0;

            if (rd || wr) begin

                active <= 1;
                reading <= rd && !wr;

                CS_N <= 0;

                rbusy <= rd && !wr;
                wbusy <= wr;

                if (wr)
                    tx_data <= {
                        8'h02,
                        8'h00,
                        word_address,
                        wdata
                    };
                else
                    tx_data <= {
                        8'h03,
                        8'h00,
                        word_address,
                        32'd0
                    };

            end

        end else begin

            if (counter == HALF - 1) begin

                counter <= 0;

                if (!CLK) begin

                    CLK <= 1;

                    if (reading && bit_count >= 32)
                        rx_data <= {
                            rx_data[30:0], MISO
                        };

                    bit_count <= bit_count + 1'b1;

                end else begin

                    CLK <= 0;

                    if (bit_count == 64) begin

                        active <= 0;
                        CS_N <= 1;

                        rbusy <= 0;
                        wbusy <= 0;

                    end else begin

                        tx_data <= {
                            tx_data[62:0], 1'b0
                        };

                    end

                end

            end else begin
                counter <= counter + 1'b1;
            end

        end

    end

endmodule
