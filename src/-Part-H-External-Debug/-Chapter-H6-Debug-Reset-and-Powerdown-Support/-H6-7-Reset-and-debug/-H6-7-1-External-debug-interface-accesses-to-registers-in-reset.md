##### ​H6.7.1 External debug interface accesses to
registers in reset

##### H6.7.1 External debug interface accesses to registers in reset

If a reset signal is asserted and the external debug interface:

- Writes a register, or indirectly writes a register or register field as a side-effect of an access:

  - Then, if the register or register field is reset by that reset signal, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the register or register field takes the reset value or the value written. The reset value might be <span class="small">UNKNOWN</span>.

  - Otherwise, the register or register field takes the value that is written.

- Reads a register, or indirectly reads a register or register field, as part of an access:

  - Then, if the register or register field is reset by that reset signal, the value returned in <span class="small">UNKNOWN</span>.

  - Otherwise, the value of the register or register field is returned.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether any register can be accessed when External Debug reset is being asserted. The result of these accesses is <span class="small">IMPLEMENTATION DEFINED</span>.
