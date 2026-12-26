##### ​G1.22.3 Register access
instructions

##### G1.22.3 Register access instructions

When an instruction is disabled or trapped, the exception is taken before execution of the instruction. This means that if the instruction is a register access instruction:

- No access is made before the exception is taken.

- Side‑effects that are normally associated with the access do not occur before the exception is taken.
