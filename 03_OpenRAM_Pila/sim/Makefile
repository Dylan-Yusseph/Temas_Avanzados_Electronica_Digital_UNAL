SIM ?= icarus
TOPLEVEL_LANG = verilog

OPENRAM_MODEL ?= $(CURDIR)/../../.deps/openram/open_ram/macros/sky130_sram_stack_32x32.v

VERILOG_SOURCES = $(CURDIR)/../rtl/stack_ram.v
VERILOG_SOURCES += $(OPENRAM_MODEL)

TOPLEVEL = stack_ram
COCOTB_TEST_MODULES = test_stack
COCOTB_HDL_TIMEUNIT = 1ns
COCOTB_HDL_TIMEPRECISION = 1ps

include $(shell cocotb-config --makefiles)/Makefile.sim
