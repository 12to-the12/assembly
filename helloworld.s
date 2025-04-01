.text
.global _start
_start:
stdout:
    mov r0, #1 @ stdout
    ldr r1, =msg_addr
    mov r2, #14 @ length of string
    mov r7, #4 @ write

    swi 0


exit:
    mov r0, #0 @ status 0
    mov r7, #1 @ exit is syscall 1
    swi 0
.data
msg_addr: .asciz "Hello, world!\n"
