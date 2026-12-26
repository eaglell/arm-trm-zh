##### ​C3.10.30
Floating-point round to integral value

##### C3.10.30 Floating-point round to integral value

The following instructions round a floating-point value to an integral floating-point value of 32-bit or 64-bit integer size.

These instructions can cause floating-point exceptions, for more information see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

<div>

| Mnemonic   | Instruction                                                               | See                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|------------|---------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FRINT32X` | Floating-point round to 32-bit integer (predicated)                       | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-266-FRINT32X?lang=en#isa_frint32x_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-266-FRINT32X?lang=en#isa_frint32x_z_p_z">FRINT32X</a> |
| `FRINT32Z` | Floating-point round to 32-bit integer, rounding toward zero (predicated) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-267-FRINT32Z?lang=en#isa_frint32z_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-267-FRINT32Z?lang=en#isa_frint32z_z_p_z">FRINT32Z</a> |
| `FRINT64X` | Floating-point round to 64-bit integer (predicated)                       | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-268-FRINT64X?lang=en#isa_frint64x_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-268-FRINT64X?lang=en#isa_frint64x_z_p_z">FRINT64X</a> |
| `FRINT64Z` | Floating-point round to 64-bit integer, rounding toward zero (predicated) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-269-FRINT64Z?lang=en#isa_frint64z_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-269-FRINT64Z?lang=en#isa_frint64z_z_p_z">FRINT64Z</a> |

Table C3-239 SVE2 Floating-point round to integral value instructions

</div>
