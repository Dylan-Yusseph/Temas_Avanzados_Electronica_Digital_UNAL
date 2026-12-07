module MappedSPIBus #(
    parameter HALF_CYCLES = 5,
    parameter RAM_WREN = 1
)(
    input wire clk,
    input wire reset,

    input wire req,
    input wire select_ram,
    input wire wr,

    input wire [23:0] address,
    input wire [31:0] wdata,

    output reg [31:0] rdata,
    output reg busy,

    output reg CLK,
    output reg CS_FLASH_N,
    output reg CS_RAM_N,

    output wire MOSI,
    input wire MISO
);

    localparam IDLE  = 2'd0;
    localparam SHIFT = 2'd1;
    localparam GAP   = 2'd2;

    localparam CW =
        HALF_CYCLES > 1 ?
        $clog2(HALF_CYCLES) : 1;

    reg [1:0] state;

    reg [CW-1:0] counter;
    reg [6:0] bit_count;
    reg [6:0] frame_length;

    reg [63:0] tx_data;
    reg [31:0] rx_data;

    reg [63:0] write_frame;

    reg device_ram;
    reg writing;
    reg sending_wren;

    assign MOSI = tx_data[63];

    always @(posedge clk) begin

        if (!reset) begin

            state <= IDLE;

            counter <= 0;
            bit_count <= 0;
            frame_length <= 0;

            tx_data <= 0;
            rx_data <= 0;
            write_frame <= 0;

            device_ram <= 0;
            writing <= 0;
            sending_wren <= 0;

            rdata <= 0;
            busy <= 0;

            CLK <= 0;
            CS_FLASH_N <= 1;
            CS_RAM_N <= 1;

        end else begin

            case (state)

            IDLE: begin

                CLK <= 0;

                CS_FLASH_N <= 1;
                CS_RAM_N <= 1;

                counter <= 0;
                bit_count <= 0;

                if (req && (!wr || select_ram)) begin

                    busy <= 1;

                    device_ram <= select_ram;
                    writing <= wr;

                    rx_data <= 0;

                    CS_FLASH_N <= select_ram;
                    CS_RAM_N <= !select_ram;

                    state <= SHIFT;

                    if (select_ram && wr && RAM_WREN) begin

                        sending_wren <= 1;
                        frame_length <= 8;

                        tx_data <= {8'h06, 56'd0};

                        write_frame <= {
                            8'h02, address, wdata
                        };

                    end else begin

                        sending_wren <= 0;
                        frame_length <= 64;

                        tx_data <= {
                            wr ? 8'h02 : 8'h03,
                            address,
                            wr ? wdata : 32'd0
                        };

                    end

                end

            end

            SHIFT: begin

                if (counter == HALF_CYCLES - 1) begin

                    counter <= 0;

                    if (!CLK) begin

                        CLK <= 1;

                        if (!writing && bit_count >= 32)
                            rx_data <= {
                                rx_data[30:0], MISO
                            };

                        bit_count <= bit_count + 1'b1;

                    end else begin

                        CLK <= 0;

                        if (bit_count == frame_length) begin

                            CS_FLASH_N <= 1;
                            CS_RAM_N <= 1;

                            if (sending_wren) begin

                                state <= GAP;

                            end else begin

                                busy <= 0;
                                state <= IDLE;

                                if (!writing) begin

                                    if (device_ram)
                                        rdata <= rx_data;

                                    else
                                        rdata <= {
                                            rx_data[7:0],
                                            rx_data[15:8],
                                            rx_data[23:16],
                                            rx_data[31:24]
                                        };

                                end

                            end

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

            GAP: begin

                if (counter == HALF_CYCLES - 1) begin

                    counter <= 0;
                    bit_count <= 0;

                    sending_wren <= 0;
                    frame_length <= 64;

                    tx_data <= write_frame;

                    CS_RAM_N <= 0;

                    state <= SHIFT;

                end else begin

                    counter <= counter + 1'b1;

                end

            end

            default: begin

                state <= IDLE;
                busy <= 0;

                CLK <= 0;
                CS_FLASH_N <= 1;
                CS_RAM_N <= 1;

            end

            endcase

        end

    end

endmodule
