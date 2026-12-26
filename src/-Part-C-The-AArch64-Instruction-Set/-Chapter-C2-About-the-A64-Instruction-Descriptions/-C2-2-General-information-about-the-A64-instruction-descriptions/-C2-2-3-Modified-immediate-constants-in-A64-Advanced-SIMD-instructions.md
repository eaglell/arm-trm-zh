##### ​C2.2.3 Modified immediate constants in A64
Advanced SIMD instructions

##### C2.2.3 Modified immediate constants in A64 Advanced SIMD instructions

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-3-Modified-immediate-constants-in-A64-Advanced-SIMD-instructions?lang=en#tbl_a64_advsimd_fp_modified_imm_values" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-3-Modified-immediate-constants-in-A64-Advanced-SIMD-instructions?lang=en#tbl_a64_advsimd_fp_modified_imm_values">Table C2-1</a> shows the modified constants available with A64 Advanced SIMD instructions.

<div>

| op  | cmode | o2  | Constant                                                                  | Type/form | Available instruction      |
|-----|-------|-----|---------------------------------------------------------------------------|-----------|----------------------------|
| x   | 0000  | 0   | `00000000 00000000 00000000 abcdefgh 00000000 00000000 00000000 abcdefgh` | `I32`     | MOVI if op=0; MVNI if op=1 |
| x   | 0001  | 0   | `00000000 00000000 00000000 abcdefgh 00000000 00000000 00000000 abcdefgh` | `I32`     | ORR if op=0; BIC if op=1   |
| x   | 0010  | 0   | `00000000 00000000 abcdefgh 00000000 00000000 00000000 abcdefgh 00000000` | `I32`     | MOVI if op=0; MVNI if op=1 |
| x   | 0011  | 0   | `00000000 00000000 abcdefgh 00000000 00000000 00000000 abcdefgh 00000000` | `I32`     | ORR if op=0; BIC if op=1   |
| x   | 0100  | 0   | `00000000 abcdefgh 00000000 00000000 00000000 abcdefgh 00000000 00000000` | `I32`     | MOVI if op=0; MVNI if op=1 |
| x   | 0101  | 0   | `00000000 abcdefgh 00000000 00000000 00000000 abcdefgh 00000000 00000000` | `I32`     | ORR if op=0; BIC if op=1   |
| x   | 0110  | 0   | `abcdefgh 00000000 00000000 00000000 abcdefgh 00000000 00000000 00000000` | `I32`     | MOVI if op=0; MVNI if op=1 |
| x   | 0111  | 0   | `abcdefgh 00000000 00000000 00000000 abcdefgh 00000000 00000000 00000000` | `I32`     | ORR if op=0; BIC if op=1   |
| x   | 1000  | 0   | `00000000 abcdefgh 00000000 abcdefgh 00000000 abcdefgh 00000000 abcdefgh` | `I16`     | MOVI if op=0; MVNI if op=1 |
| x   | 1001  | 0   | `00000000 abcdefgh 00000000 abcdefgh 00000000 abcdefgh 00000000 abcdefgh` | `I16`     | ORR if op=0; BIC if op=1   |
| x   | 1010  | 0   | `abcdefgh 00000000 abcdefgh 00000000 abcdefgh 00000000 abcdefgh 00000000` | `I16`     | MOVI if op=0; MVNI if op=1 |
| x   | 1011  | 0   | `abcdefgh 00000000 abcdefgh 00000000 abcdefgh 00000000 abcdefgh 00000000` | `I16`     | ORR if op=0; BIC if op=1   |
| 0   | 1100  | 0   | `00000000 00000000 abcdefgh 11111111 00000000 00000000 abcdefgh 11111111` | `I32`     | MOVI                       |
| 1   | 1100  | 0   | `00000000 00000000 abcdefgh 11111111 00000000 00000000 abcdefgh 11111111` | `I32`     | MVNI                       |
| 0   | 1101  | 0   | `00000000 abcdefgh 11111111 11111111 00000000 abcdefgh 11111111 11111111` | `I32`     | MOVI                       |
| 1   | 1101  | 0   | `00000000 abcdefgh 11111111 11111111 00000000 abcdefgh 11111111 11111111` | `I32`     | MVNI                       |
| 0   | 1110  | 0   | `abcdefgh abcdefgh abcdefgh abcdefgh abcdefgh abcdefgh abcdefgh abcdefgh` | `I8`      | MOVI                       |
| 1   | 1110  | 0   | `aaaaaaaa bbbbbbbb cccccccc dddddddd eeeeeeee ffffffff gggggggg hhhhhhhh` | `I64`     | MOVI                       |
| 0   | 1111  | 0   | `aBbbbbbc defgh000 00000000 00000000 aBbbbbbc defgh000 00000000 00000000` | `F32 x 2` | FMOV (vector, immediate)   |
| 0   | 1111  | 1   | `aBbbcdef gh000000 aBbbcdef gh000000 aBbbcdef gh000000 aBbbcdef gh000000` | `F16 x 4` | FMOV (vector, immediate)   |
| 1   | 1111  | 0   | `aBbbbbbb bbcdefgh 00000000 00000000 00000000 00000000 00000000 00000000` | `F64`     | FMOV (vector, immediate)   |

Table C2-1 Modified immediate constants for A64 Advanced SIMD instructions

</div>

In the table, `x` indicates that the bit can be either 0 or 1, and `B` = NOT(`b`).

For the `FMOV (vector, immediate)` instruction, the constants shown in this table correspond to those described in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#cjafafai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#cjafafai">Modified immediate constants in A64 floating-point instructions</a>.
