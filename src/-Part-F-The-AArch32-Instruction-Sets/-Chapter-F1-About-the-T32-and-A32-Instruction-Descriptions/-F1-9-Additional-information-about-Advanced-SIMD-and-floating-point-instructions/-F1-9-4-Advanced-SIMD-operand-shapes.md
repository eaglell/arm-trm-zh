##### ​F1.9.4 Advanced SIMD operand
shapes

##### F1.9.4 Advanced SIMD operand shapes

The `<shape>` field provides additional variants of some instructions. <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-4-Advanced-SIMD-operand-shapes?lang=en#tbl_cfhdigaa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-4-Advanced-SIMD-operand-shapes?lang=en#tbl_cfhdigaa">Table F1-11</a> provides definitions of the shapes. Operand shapes are not available for every instruction.

<div>

| \<shape\> | Meaning                                                                             | Typical register shape |            |
|-----------|-------------------------------------------------------------------------------------|------------------------|------------|
| (none)    | The operands and result are all the same width.                                     | Dd, Dn, Dm             | Qd, Qn, Qm |
| L         | Long operation - result is twice the width of both operands                         | Qd, Dn, Dm             |            |
| N         | Narrow operation - result is half the width of both operands                        | Dd, Qn, Qm             |            |
| W         | Wide operation - result and first operand are twice the width of the second operand | Qd, Qn, Dm             |            |

Table F1-11 Advanced SIMD operand shapes

</div>

> #### Note
>
> - Some assemblers support a Q shape specifier, which requires all operands to be Q registers. An example of using this specifier is `VADDQ.S32 q0, q1, q2`. This is not standard UAL, and Arm recommends that programmers do not use a Q shape specifier.
>
> - A disassembler must not generate any shape specifier not shown in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-4-Advanced-SIMD-operand-shapes?lang=en#tbl_cfhdigaa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-4-Advanced-SIMD-operand-shapes?lang=en#tbl_cfhdigaa">Table F1-11</a>.
