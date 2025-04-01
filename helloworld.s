/* -- hello01.s */
.data

greeting:
 .asciz "Hello world"

.balign 4
return: .word 0

.text

.global main
main:
    ldr r1, address_of_return     /*   r1 ← &address_of_return */
    str lr, [r1]                  /*   *r1 ← lr */

    ldr r1, address_of_greeting   /* r0 ← &address_of_greeting */
    mov r0, #1 @ stdout
    mov r2, #1 @ one char at a time
    mov r7, #4 @ write

    swi 0
    swi 0
    swi 0

    ldr r1, address_of_return     /* r1 ← &address_of_return */
    ldr lr, [r1]                  /* lr ← *r1 */
    bx lr                         /* return from main */
address_of_greeting: .word greeting
address_of_return: .word return

