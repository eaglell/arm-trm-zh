##### ​C3.11.1 Clamp to minimum/maximum

##### C3.11.1 Clamp to minimum/maximum

Clamp each element in the destination vectors to between the minimum value in the corresponding element of the first source vector and the maximum value in the corresponding element of the second source vector and destructively place the clamped results in the corresponding elements of the destination vectors.

###### C3.11.1.1 Floating-point clamp to minimum/maximum

<div>

| Mnemonic  | Instruction                                                 | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------|-------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `BFCLAMP` | Multi-vector BFloat16 clamp to minimum/maximum number       | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-12-BFCLAMP?lang=en#isa_bfclamp_mz_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-12-BFCLAMP?lang=en#isa_bfclamp_mz_zz">BFCLAMP</a> |
| `FCLAMP`  | Multi-vector floating-point clamp to minimum/maximum number | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-62-FCLAMP?lang=en#isa_fclamp_mz_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-62-FCLAMP?lang=en#isa_fclamp_mz_zz">FCLAMP</a>      |

Table C3-249 SME2 Floating-point clamp to minimum/maximum instructions

</div>

###### C3.11.1.2 Integer clamp to minimum/maximum

<div>

| Mnemonic | Instruction                                    | See                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|----------|------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `SCLAMP` | Multi-vector signed clamp to minimum/maximum   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-198-SCLAMP?lang=en#isa_sclamp_mz_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-198-SCLAMP?lang=en#isa_sclamp_mz_zz">SCLAMP</a> |
| `UCLAMP` | Multi-vector unsigned clamp to minimum/maximum | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-288-UCLAMP?lang=en#isa_uclamp_mz_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-288-UCLAMP?lang=en#isa_uclamp_mz_zz">UCLAMP</a> |

Table C3-250 SME2 Integer clamp to minimum/maximum instructions

</div>
