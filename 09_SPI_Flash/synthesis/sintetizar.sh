#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

yosys -Q -l evidencias/sintesis_flash.txt \
-p "read_verilog rtl/MappedSPIFlash.v;
synth -top MappedSPIFlash;
check -assert;
stat;
write_verilog -noattr synthesis/MappedSPIFlash_netlist.v"

yosys -Q -l evidencias/sintesis_soc_flash.txt \
-p "read_verilog rtl/femtorv32_quark.v;
read_verilog rtl/MappedSPIFlash.v;
read_verilog rtl/soc_flash.v;
synth -top soc_flash;
check -assert;
stat;
write_verilog -noattr synthesis/soc_flash_netlist.v"
