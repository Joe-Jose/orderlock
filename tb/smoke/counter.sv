// Toolchain smoke-test DUT, NOT part of OrderLock.
// 8-bit up-counter with synchronous active-high reset and enable.
// It exists only to prove that cocotb + Verilator/Icarus work on this machine.
`default_nettype none

module counter #(
    parameter int W = 8
) (
    input  wire logic         clk,
    input  wire logic         rst,
    input  wire logic         en,
    output      logic [W-1:0] q
);
    always_ff @(posedge clk) begin
        if (rst)     q <= '0;
        else if (en) q <= q + 1'b1;
    end
endmodule

`default_nettype wire
