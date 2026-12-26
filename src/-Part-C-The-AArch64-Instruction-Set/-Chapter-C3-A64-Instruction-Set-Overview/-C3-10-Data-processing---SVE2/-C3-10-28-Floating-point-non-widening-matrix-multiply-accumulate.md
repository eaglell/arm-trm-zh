##### ​C3.10.28 Floating-point non-widening matrix
multiply-accumulate

##### C3.10.28 Floating-point non-widening matrix multiply-accumulate

###### C3.10.28.1 BFloat16 floating-point non-widening matrix multiply-accumulate

The BFloat16 `BFMMLA` (non-widening) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sve_b16mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sve_b16mm">FEAT_SVE_B16MM</a>. This instruction delimits each source and destination vector into 64-bit segments. The 64-bit segments are organized as follows:

- In the first source vector, a 2x2 matrix of BFloat16 values in row-by-row order.

- In the second source vector, a 2x2 matrix of BFloat16 values in column-by-column order.

- In the destination vector, a 2x2 matrix of BFloat16 values in row-by-row order.

This instruction multiplies the 2x2 matrix in each segment of the first source vector with the corresponding 2x2 matrix in each segment of the second source vector

This instruction computes a two-way BFloat16 sum-of-products which are accumulated into each BFloat16 destination element. Each of the intermediate products is rounded before they are summed, and the intermediate sum is rounded before accumulation into the destination element. This is equivalent to performing a 2-way dot product per destination element.

<div>

| Mnemonic | Instruction                         | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `BFMMLA` | BFloat16 matrix multiply-accumulate | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-69-BFMMLA--non-widening-?lang=en#isa_bfmmla_z16_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-69-BFMMLA--non-widening-?lang=en#isa_bfmmla_z16_zzz">BFMMLA (non-widening)</a> |

Table C3-235 SVE2 BFloat16 floating-point matrix multiply-accumulate instructions

</div>

###### C3.10.28.2 Half-precision non-widening matrix multiply-accumulate

The half-precision variant of `FMMLA` (non-widening) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16mm">FEAT_F16MM</a>. For additional information on the single-precision and double-precision variants of this instruction, see SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-9-Data-processing---SVE/-C3-9-5-SVE-Vector-floating-point-operations?lang=en#babegjbgi0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-9-Data-processing---SVE/-C3-9-5-SVE-Vector-floating-point-operations?lang=en#babegjbgi0">Vector floating-point operations</a>.

This instruction delimits each source and destination vector into 64-bit segments. The segments are organized as follows:

- In the first source vector, a 2x2 matrix of half-precision values in row-by-row order.

- In the second source vector, a 2x2 matrix of half-precision values in column-by-column order.

- In the destination vector, a 2x2 matrix of half-precision values in row-by-row order.

This instruction multiplies the 2x2 matrix in each segment of the first source vector with the corresponding 2x2 matrix in each segment of the second source vector.

This instruction computes a two-way half-precision sum-of-products which are accumulated into each half-precision destination element. Each of the intermediate products is rounded before they are summed, and the intermediate sum is rounded before accumulation into the destination element. This is equivalent to performing a 2-way dot product per destination element.

<div>

| Mnemonic | Instruction                               | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FMMLA`  | Floating-point matrix multiply-accumulate | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz">FMMLA (non-widening)</a> |

Table C3-236 SVE2 non-widening matrix multiply-accumulate instructions

</div>
