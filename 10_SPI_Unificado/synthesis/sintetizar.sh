#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

BB="$(realpath ../.deps/openram/src)"

yosys -Q -l evidencias/sintesis_bus_spi.txt -p "
read_verilog rtl/MappedSPIBus.v;
synth -top MappedSPIBus;
check -assert;
stat;
write_verilog -noattr synthesis/MappedSPIBus_netlist.v
"

yosys -Q -l evidencias/sintesis_soc_unificado.txt -p "
read_verilog -lib $BB/sky130_sram_stack_32x32_bb.v;
read_verilog -lib $BB/sky130_sram_miniram_32x32_bb.v;
read_verilog rtl/femtorv32_quark.v;
read_verilog rtl/MappedSPIBus.v;
read_verilog rtl/stack_ram.v;
read_verilog rtl/variable_ram.v;
read_verilog rtl/soc_unificado.v;
synth -top soc_unificado;
check -assert;
stat;
write_verilog -noattr synthesis/soc_unificado_netlist.v
"
