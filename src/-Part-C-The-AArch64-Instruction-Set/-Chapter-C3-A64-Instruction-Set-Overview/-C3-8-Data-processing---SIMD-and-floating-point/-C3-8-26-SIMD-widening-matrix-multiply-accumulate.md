##### ​C3.8.26 SIMD widening matrix
multiply-accumulate

##### C3.8.26 SIMD widening matrix multiply-accumulate

###### C3.8.26.1 Floating-point widening matrix multiply-accumulate

The `FMMLA` (widening, half-precision to single-precision) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16f32mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16f32mm">FEAT_F16F32MM</a>. The source and destination vectors of this instruction are organized as follows:

- In the first source vector, a 2x4 matrix of half-precision values in row-by-row order.

- In the second source vector, a 4x2 matrix of half-precision values in column-by-column order.

- In the destination vector, a 2x2 matrix of single-precision values in row-by-row order.

This instruction accumulates the dot product of four adjacent half-precision source elements into a single-precision destination element. Each of the two fused two-way sum-of-products is rounded to single-precision before they are summed, and the intermediate sum is rounded before addition to the single-precision destination element. This is equivalent to performing a 4-way dot product per destination element.

<div>

| Mnemonic | Instruction                                                   | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|----------|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FMMLA`  | Half-precision matrix multiply-accumulate to single-precision | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-156-FMMLA--widening--half-precision-to-single-precision-?lang=en#isa_fmmla_advsimd_fp16fp32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-156-FMMLA--widening--half-precision-to-single-precision-?lang=en#isa_fmmla_advsimd_fp16fp32">FMMLA (widening, half-precision to single-precision)</a> |

Table C3-141 SIMD floating-point matrix multiply-accumulate instructions

</div>

###### C3.8.26.2 FP8 floating-point widening matrix multiply-accumulate

The FP8 `FMMLA` (widening, 8-bit floating-point to single-precision) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f32mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f32mm">FEAT_F8F32MM</a>. The source and destination vectors of this instruction are organized as follows:

- In the first source vector, a 2x8 matrix of 8-bit floating-point values in row-by-row order.

- In the second source vector, an 8x2 matrix of 8-bit floating-point values in column-by-column order.

- In the destination vector, a 2x2 matrix of single-precision values in row-by-row order.

One matrix multiplication is performed per vector and accumulated into the destination vector. This is equivalent to performing a 8-way dot product per destination element.

The FP8 `FMMLA` (widening, 8-bit floating-point to half-precision) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f16mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f16mm">FEAT_F8F16MM</a>. This instruction delimits each source and destination vector into 64-bit segments. The 64-bit segments are organized as follows:

- In the first source vector, a 2x4 matrix of 8-bit floating-point values in row-by-row order.

- In the second source vector, a 4x2 matrix of 8-bit floating-point values in column-by-column order.

- In the destination vector, a 2x2 matrix of half-precision values in row-by-row order.

One matrix multiplication is performed per vector segment and accumulated into the destination vector segment. This is equivalent to performing a 4-way dot product per destination element.

These instructions generate a fused, downscaled sum-of-products and accumulate into each destination element, without intermediate rounding.

For these instructions, the intermediate sum of products is downscaled by subtracting the value in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.LSCALE from its unbounded exponent. For more information, see the instruction descriptions.

<div>

| Mnemonic | Instruction                                                         | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|----------|---------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FMMLA`  | 8-bit floating-point matrix multiply-accumulate to half-precision   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-157-FMMLA--widening--8-bit-floating-point-to-half-precision-?lang=en#isa_fmmla_fp8fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-157-FMMLA--widening--8-bit-floating-point-to-half-precision-?lang=en#isa_fmmla_fp8fp16">FMMLA (widening, 8-bit floating-point to half-precision)</a>       |
|          | 8-bit floating-point matrix multiply-accumulate to single-precision | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-158-FMMLA--widening--8-bit-floating-point-to-single-precision-?lang=en#isa_fmmla_fp8fp32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-158-FMMLA--widening--8-bit-floating-point-to-single-precision-?lang=en#isa_fmmla_fp8fp32">FMMLA (widening, 8-bit floating-point to single-precision)</a> |

Table C3-142 SIMD FP8 widening matrix multiply-accumulate instructions

</div>

###### C3.8.26.3 Integer widening matrix multiply-accumulate

The integer matrix multiply-accumulate instructions are implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_i8mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_i8mm">FEAT_I8MM</a>.

The source and destination vectors of this instruction are organized as follows:

- In the first source vector, a 2x8 matrix of 8-bit integers in row-by-row order.

- In the second source vector, an 8x2 matrix of 8-bit integers in column-by-column order.

- In the destination vector, a 2x2 matrix of 32-bit integers in row-by-row order.

One matrix multiplication is performed per vector and accumulated into the destination vector. This is equivalent to performing a 8-way dot product per destination element.

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-26-SIMD-widening-matrix-multiply-accumulate?lang=en#tbl_cjagihbfb3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-26-SIMD-widening-matrix-multiply-accumulate?lang=en#tbl_cjagihbfb3">Table C3-143</a> shows these instructions.

<div>

| Mnemonic | Instruction                                                                             | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|----------|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `SMMLA`  | Signed 8-bit integer matrix multiply-accumulate to 32-bit integer (vector)              | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-326-SMMLA--vector-?lang=en#isa_smmla_advsimd_vec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-326-SMMLA--vector-?lang=en#isa_smmla_advsimd_vec">SMMLA (vector)</a>      |
| `UMMLA`  | Unsigned 8-bit integer matrix multiply-accumulate to 32-bit integer (vector)            | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-433-UMMLA--vector-?lang=en#isa_ummla_advsimd_vec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-433-UMMLA--vector-?lang=en#isa_ummla_advsimd_vec">UMMLA (vector)</a>      |
| `USMMLA` | Unsigned and signed 8-bit integer matrix multiply-accumulate to 32-bit integer (vector) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-456-USMMLA--vector-?lang=en#isa_usmmla_advsimd_vec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-456-USMMLA--vector-?lang=en#isa_usmmla_advsimd_vec">USMMLA (vector)</a> |

Table C3-143 SIMD integer widening matrix multiply-accumulate instructions

</div>
