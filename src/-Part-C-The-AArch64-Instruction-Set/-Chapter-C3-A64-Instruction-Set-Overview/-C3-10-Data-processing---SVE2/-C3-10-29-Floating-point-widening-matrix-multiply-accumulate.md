##### ​C3.10.29 Floating-point widening matrix
multiply-accumulate

##### C3.10.29 Floating-point widening matrix multiply-accumulate

###### C3.10.29.1 Floating-point widening matrix multiply-accumulate

The `FMMLA` (widening, FP16 to FP32) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve_f16f32mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve_f16f32mm">FEAT_SVE_F16F32MM</a>. This instruction delimits each source and destination vector into 128-bit segments. The 128-bit segments are organized as follows:

- In the first source vector, a 2x4 matrix of half-precision values in row-by-row order.

- In the second source vector, a 4x2 matrix of half-precision values in column-by-column order.

- In the destination vector, a 2x2 matrix of single-precision values in row-by-row order.

One matrix multiplication is performed per vector segment and accumulated into the destination vector segment.

The intermediate single-precision sums-of-products are rounded before they are summed, and the intermediate sum is rounded before addition to the single-precision destination elements. This is equivalent to performing a 4-way dot product per destination element.

<div>

| Mnemonic | Instruction                                                   | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FMMLA`  | Half-precision matrix multiply-accumulate to single-precision | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-246-FMMLA--widening--FP16-to-FP32-?lang=en#isa_fmmla_z32_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-246-FMMLA--widening--FP16-to-FP32-?lang=en#isa_fmmla_z32_zzz">FMMLA (widening, FP16 to FP32)</a> |

Table C3-237 SVE2 floating-point widening matrix multiply-accumulate instructions

</div>

###### C3.10.29.2 FP8 floating-point widening matrix multiply-accumulate

The FP8 `FMMLA` (widening, FP8 to FP32) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f32mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f32mm">FEAT_F8F32MM</a>. This instruction delimits each source and destination vector into 128-bit segments. The 128-bit segments are organized as follows:

- In the first source vector, a 2x8 matrix of 8-bit floating-point values in row-by-row order.

- In the second source vector, an 8x2 matrix of 8-bit floating-point values in column-by-column order.

- In the destination vector, a 2x2 matrix of single-precision values in row-by-row order.

One matrix multiplication is performed per vector segment and accumulated into the destination vector segment. This is equivalent to performing a 8-way dot product per destination element.

The FP8 `FMMLA` (widening, FP8 to FP16) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f16mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_f8f16mm">FEAT_F8F16MM</a>. This instruction delimits each source and destination vector into 64-bit segments. The 64-bit segments are organized as follows:

- In the first source vector, a 2x4 matrix of 8-bit floating-point values in row-by-row order.

- In the second source vector, a 4x2 matrix of 8-bit floating-point values in column-by-column order.

- In the destination vector, a 2x2 matrix of half-precision values in row-by-row order.

One matrix multiplication is performed per vector segment and accumulated into the destination vector segment. This is equivalent to performing a 4-way dot product per destination element.

These instructions generate a fused, downscaled sum-of-products and accumulate into each destination element, without intermediate rounding. For these instructions, the intermediate sum of products is downscaled by subtracting the value in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.LSCALE from its unbounded exponent. For more information, see the instruction descriptions.

<div>

| Mnemonic | Instruction                                                         | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|----------|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FMMLA`  | 8-bit floating-point matrix multiply-accumulate to half-precision   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-244-FMMLA--widening--FP8-to-FP16-?lang=en#isa_fmmla_z16_zz8z8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-244-FMMLA--widening--FP8-to-FP16-?lang=en#isa_fmmla_z16_zz8z8">FMMLA (widening, FP8 to FP16)</a> |
|          | 8-bit floating-point matrix multiply-accumulate to single-precision | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-245-FMMLA--widening--FP8-to-FP32-?lang=en#isa_fmmla_z32_zz8z8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-245-FMMLA--widening--FP8-to-FP32-?lang=en#isa_fmmla_z32_zz8z8">FMMLA (widening, FP8 to FP32)</a> |

Table C3-238 SVE2 FP8 Floating-point matrix multiply-accumulate instructions

</div>
