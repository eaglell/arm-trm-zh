##### ​F1.7.6 The SP and the use of
0b1101 as a register specifier in T32 and A32
instructions

##### F1.7.6 The SP and the use of `0b1101` as a register specifier in T32 and A32 instructions

In the T32 and A32 instruction sets, Arm recommends that the use of `0b1101` as a register specifier specifies the SP.

> #### Note
>
> - The recommendation that the register specifier `0b1101` is used only to specify the SP applies to both the T32 and the A32 instruction sets.
>
> - Despite this recommendation, T32 instructions that can access R13, or the SP, behave predictably from the introduction of Armv8.
