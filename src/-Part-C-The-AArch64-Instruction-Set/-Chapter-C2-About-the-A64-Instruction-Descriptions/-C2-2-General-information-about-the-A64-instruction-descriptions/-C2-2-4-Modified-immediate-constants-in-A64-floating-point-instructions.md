##### ​C2.2.4 Modified immediate constants in A64
floating-point instructions

##### C2.2.4 Modified immediate constants in A64 floating-point instructions

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#tbl_cjajifaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#tbl_cjajifaj">Table C2-2</a> shows the immediate constants available in `FMOV` (scalar, immediate) and `FMOV` (vector, immediate) floating-point instructions.

<div>

| Data type | immediate | Constant<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#fn_tbl_cjajifaj_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#fn_tbl_cjajifaj_a"><sup>a</sup></a> |
|-----------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `F16`     | abcdefgh  | `aBbbcdef gh000000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `F32`     | abcdefgh  | `aBbbbbbc defgh000 00000000 00000000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `F64`     | abcdefgh  | `aBbbbbbb bbcdefgh 00000000 00000000 00000000 00000000 00000000 00000000`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

Table C2-2 A64 Floating-point modified immediate constants

<div>

<span id="fn_tbl_cjajifaj_a">a.</span> In this column, `B` = NOT(`b`). The bit pattern represents the floating-point number (-1)<sup>S</sup> × 2<sup>exp</sup> × mantissa, where S = `UInt(a)`, exp = `UInt(NOT(b):c:d)-3` and mantissa = `(16+UInt(e:f:g:h))/16`.

</div>

</div>

The immediate value shown in the table is either:

- The value of the `imm8` field for an `FMOV` (scalar, immediate) instruction, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-162-FMOV--scalar--immediate-?lang=en#isa_fmov_float_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-162-FMOV--scalar--immediate-?lang=en#isa_fmov_float_imm">FMOV (scalar, immediate)</a>.

- The value obtained by concatenating the `a:b:c:d:e:f:g:h` fields for an `FMOV` (vector, immediate) instruction, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-159-FMOV--vector--immediate-?lang=en#isa_fmov_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-159-FMOV--vector--immediate-?lang=en#isa_fmov_advsimd">FMOV (vector, immediate)</a>.

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#tbl_cjaehgbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#tbl_cjaehgbg">Table C2-3</a> shows the floating-point constant values encoded in the `b:c:d:e:f:g:h` fields of the `FMOV` (vector, immediate) instruction.

<div>

| efgh   | bcd   |       |       |       |           |          |         |        |
|--------|-------|-------|-------|-------|-----------|----------|---------|--------|
|        | `000` | `001` | `010` | `011` | `100`     | `101`    | `110`   | `111`  |
| `0000` | 2.0   | 4.0   | 8.0   | 16.0  | 0.125     | 0.25     | 0.5     | 1.0    |
| `0001` | 2.125 | 4.25  | 8.5   | 17.0  | 0.1328125 | 0.265625 | 0.53125 | 1.0625 |
| `0010` | 2.25  | 4.5   | 9.0   | 18.0  | 0.140625  | 0.28125  | 0.5625  | 1.125  |
| `0011` | 2.375 | 4.75  | 9.5   | 19.0  | 0.1484375 | 0.296875 | 0.59375 | 1.1875 |
| `0100` | 2.5   | 5.0   | 10.0  | 20.0  | 0.15625   | 0.3125   | 0.625   | 1.25   |
| `0101` | 2.625 | 5.25  | 10.5  | 21.0  | 0.1640625 | 0.328125 | 0.65625 | 1.3125 |
| `0110` | 2.75  | 5.5   | 11.0  | 22.0  | 0.171875  | 0.34375  | 0.6875  | 1.375  |
| `0111` | 2.875 | 5.75  | 11.5  | 23.0  | 0.1796875 | 0.359375 | 0.71875 | 1.4375 |
| `1000` | 3.0   | 6.0   | 12.0  | 24.0  | 0.1875    | 0.375    | 0.75    | 1.5    |
| `1001` | 3.125 | 6.25  | 12.5  | 25.0  | 0.1953125 | 0.390625 | 0.78125 | 1.5625 |
| `1010` | 3.25  | 6.5   | 13.0  | 26.0  | 0.203125  | 0.40625  | 0.8125  | 1.625  |
| `1011` | 3.375 | 6.75  | 13.5  | 27.0  | 0.2109375 | 0.421875 | 0.84375 | 1.6875 |
| `1100` | 3.5   | 7.0   | 14.0  | 28.0  | 0.21875   | 0.4375   | 0.875   | 1.75   |
| `1101` | 3.625 | 7.25  | 14.5  | 29.0  | 0.2265625 | 0.453125 | 0.90625 | 1.8125 |
| `1110` | 3.75  | 7.5   | 15.0  | 30.0  | 0.234375  | 0.46875  | 0.9375  | 1.875  |
| `1111` | 3.875 | 7.75  | 15.5  | 31.0  | 0.2421875 | 0.484375 | 0.96875 | 1.9375 |

Table C2-3 Floating-point constant values

</div>

###### C2.2.4.1 Operation of modified immediate constants, floating-point instructions

For an A64 floating-point instruction that uses a modified immediate constant, the operation described by the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-386-VFPExpandImm?lang=en#asl_func_vfpexpandimm_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-386-VFPExpandImm?lang=en#asl_func_vfpexpandimm_2"><code>VFPExpandImm</code></a>`()` pseudocode function returns the value of the immediate constant.
