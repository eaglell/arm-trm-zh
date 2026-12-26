##### ​F1.9.9 Advanced SIMD scalars

##### F1.9.9 Advanced SIMD scalars

Advanced SIMD scalars can be 8-bit, 16-bit, 32-bit, or 64-bit. Instructions other than multiply instructions can access any element in the register set. The instruction syntax refers to the scalars using an index into a doubleword vector. The descriptions of the individual instructions contain details of the encodings.

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-9-Advanced-SIMD-scalars?lang=en#tbl_cjacfhde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-9-Advanced-SIMD-scalars?lang=en#tbl_cjacfhde">Table F1-16</a> shows the form of encoding for scalars used in multiply instructions. These instructions cannot access scalars in some registers. The descriptions of the individual instructions contain cross references to this section where appropriate.

32-bit Advanced SIMD scalars, when used as single-precision floating-point numbers, are equivalent to Floating-point single-precision registers. That is, `Dm[x]` in a 32-bit context (0 \<= `m` \<= 15, 0 \<= `x` \<=1) is equivalent to `S[2m + x]`.

<div>

| Scalar mnemonic | Usual usage    | Scalar size | Register specifier | Index specifier | Accessible registers |
|-----------------|----------------|-------------|--------------------|-----------------|----------------------|
| `<Dm[x]>`       | Second operand | 16-bit      | Vm\[2:0\]          | M, Vm\[3\]      | D0-D7                |
|                 |                | 32-bit      | Vm\[3:0\]          | M               | D0-D15               |

Table F1-16 Encoding of scalars in multiply instructions

</div>
