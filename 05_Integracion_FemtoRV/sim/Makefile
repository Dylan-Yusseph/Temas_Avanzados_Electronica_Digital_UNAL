SIM ?= icarus
TOPLEVEL_LANG = verilog

OPENRAM_DIR ?= $(CURDIR)/../../.deps/openram/open_ram/macros

DESIGN_SOURCES ?= $(wildcard $(CURDIR)/../rtl/*.v)

VERILOG_SOURCES = $(DESIGN_SOURCES)

VERILOG_SOURCES += $(OPENRAM_DIR)/sky130_sram_stack_32x32.v
VERILOG_SOURCES += $(OPENRAM_DIR)/sky130_sram_miniram_32x32.v

TOPLEVEL = soc_memorias
COCOTB_TEST_MODULES = test_integracion

COCOTB_HDL_TIMEUNIT = 1ns
COCOTB_HDL_TIMEPRECISION = 1ps

include $(shell cocotb-config --makefiles)/Makefile.sim

.PHONY: sim_post_syn

sim_post_syn:
	$(MAKE) sim \
	DESIGN_SOURCES=$(CURDIR)/../synthesis/soc_memorias_netlist.v \
	SIM_BUILD=sim_build/post_syn \
	COCOTB_RESULTS_FILE=results_post_syn.xml
