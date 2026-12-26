##### ​C3.10.26 Clamp to minimum/maximum

##### C3.10.26 Clamp to minimum/maximum

Clamp each element in the destination vectors to between the minimum value in the corresponding element of the first source vector and the maximum value in the corresponding element of the second source vector and destructively place the clamped results in the corresponding elements of the destination vector.

###### C3.10.26.1 Floating-point clamp to minimum/maximum

<div>

| Mnemonic  | Instruction                                    | See                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-----------|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `BFCLAMP` | BFloat16 clamp to minimum/maximum number       | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-47-BFCLAMP?lang=en#isa_bfclamp_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-47-BFCLAMP?lang=en#isa_bfclamp_z_zz">BFCLAMP</a> |
| `FCLAMP`  | Floating-point clamp to minimum/maximum number | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-167-FCLAMP?lang=en#isa_fclamp_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-167-FCLAMP?lang=en#isa_fclamp_z_zz">FCLAMP</a>    |

Table C3-231 SVE2.1 Floating-point clamp to minimum/maximum instructions

</div>

###### C3.10.26.2 Integer clamp to minimum/maximum

<div>

| Mnemonic | Instruction                       | See                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|----------|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `SCLAMP` | Signed clamp to minimum/maximum   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-575-SCLAMP?lang=en#isa_sclamp_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-575-SCLAMP?lang=en#isa_sclamp_z_zz">SCLAMP</a> |
| `UCLAMP` | Unsigned clamp to minimum/maximum | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-823-UCLAMP?lang=en#isa_uclamp_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-823-UCLAMP?lang=en#isa_uclamp_z_zz">UCLAMP</a> |

Table C3-232 SVE2.1 Integer clamp to minimum/maximum instructions

</div>
