SIM ?= icarus
TOPLEVEL_LANG ?= verilog

DESIGN_SOURCE ?= $(CURDIR)/../rtl/MappedSPIFlash.v

VERILOG_SOURCES = $(DESIGN_SOURCE)

TOPLEVEL = MappedSPIFlash

COCOTB_TEST_MODULES = test_flash

COCOTB_HDL_TIMEUNIT = 1ns
COCOTB_HDL_TIMEPRECISION = 1ps

include $(shell cocotb-config --makefiles)/Makefile.sim

.PHONY: sim_post_syn

sim_post_syn:
	$(MAKE) sim \
	DESIGN_SOURCE=$(CURDIR)/../synthesis/MappedSPIFlash_netlist.v \
	SIM_BUILD=sim_build/post_syn \
	COCOTB_RESULTS_FILE=results_post_syn.xml
