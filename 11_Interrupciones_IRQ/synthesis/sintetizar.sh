#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

BB="$(realpath ../.deps/openram/src)"

yosys -Q -l evidencias/sintesis_cpu_irq.txt \
-p 'read_verilog rtl/femtorv32_quark.v;
synth -top FemtoRV32;
check -assert;
select -assert-none t:$_DLATCH_* t:$dlatch;
stat;
write_verilog -noattr synthesis/FemtoRV32_irq_netlist.v'

yosys -Q -l evidencias/sintesis_soc_irq.txt -p "
read_verilog -lib $BB/sky130_sram_stack_32x32_bb.v;
read_verilog -lib $BB/sky130_sram_miniram_32x32_bb.v;
read_verilog rtl/femtorv32_quark.v;
read_verilog rtl/MappedSPIBus.v;
read_verilog rtl/stack_ram.v;
read_verilog rtl/variable_ram.v;
read_verilog rtl/soc_unificado.v;
synth -top soc_unificado;
check -assert;
select -assert-none t:\$_DLATCH_* t:\$dlatch;
stat;
write_verilog -noattr synthesis/soc_irq_netlist.v
"
