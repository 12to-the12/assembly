.text
.global _start
.set length, 0xe
_start:
stdout:

    mov r2, #length @ length of string
    ldr r1, =msg_addr
    mov r7, #4 @ write
    mov r3, #9 @ loop counter
loop:

    mov r0, #1 @ 1 is fd for stdout
    svc 0
    sub r3, #1
    cmp r3, #1
    bgt loop

exit:
    mov r0, #0 @ status 0
    mov r7, #1 @ exit is syscall 1
    swi 0
    mov r1, r2
.data
msg_addr: .asciz "Hello, world!\n"
