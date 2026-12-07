ENTRY(_start)

MEMORY
{
    ROM   (rx) : ORIGIN = 0x00000000, LENGTH = 1K
    RAM   (rw) : ORIGIN = 0x00020000, LENGTH = 64
    STACK (rw) : ORIGIN = 0x00030000, LENGTH = 128
}

SECTIONS
{
    .text : {
        *(.text*)
    } > ROM

    .data : {
        *(.data*)
    } > RAM

    .bss (NOLOAD) : {
        *(.bss*)
    } > RAM

    _stack_top = ORIGIN(STACK) + LENGTH(STACK);
}
