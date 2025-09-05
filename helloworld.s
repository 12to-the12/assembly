.global _start
.align 2
_start:
    mov x0, #1 ; stdout
    adr X1, msg_addr ; message adr
    mov x2, #0xe ; message length
    mov x16, #4 ; write param

    mov x3, #9 ; loop counter

loop:
    mov x0, #1 ; stdout
    adr X1, msg_addr ; message adr
    svc #1
    sub x3, x3, #1
    cmp x3, #1
    bgt loop

exit:
    mov x0, #0 ; exit syscall
    mov x16, #1 ; all is well
    svc #1
msg_addr: .asciz "Hello, world!\n"
