##### ​C3.8.25 SIMD non-widening matrix
multiply-accumulate

##### C3.8.25 SIMD non-widening matrix multiply-accumulate

The `FMMLA` (non-widening) instruction is implemented by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16mm">FEAT_F16MM</a>. This instruction delimits each source and destination vector into 64-bit segments. The 64-bit segments are organized as follows:

- In the first source vector, a 2x2 matrix of half-precision values in row-by-row order.

- In the second source vector, a 2x2 matrix of half-precision values in column-by-column order.

- In the destination vector, a 2x2 matrix of half-precision values in row-by-row order.

One matrix multiplication is performed per vector segment and accumulated into the destination vector segment.

This instruction accumulates the dot product of two adjacent half-precision source elements into a half-precision destination element. Each of the two half-precision products is rounded before they are summed, and the intermediate sum is rounded before addition to the half-precision destination element. This is equivalent to performing a 2-way dot product per destination element.

<div>

| Mnemonic | Instruction                               | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|----------|-------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FMMLA`  | Half-precision matrix multiply-accumulate | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-155-FMMLA--non-widening-?lang=en#isa_fmmla_advsimd_fp16fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-155-FMMLA--non-widening-?lang=en#isa_fmmla_advsimd_fp16fp16">FMMLA (non-widening)</a> |

Table C3-140 SIMD non-widening matrix multiply-accumulate instructions

</div>
