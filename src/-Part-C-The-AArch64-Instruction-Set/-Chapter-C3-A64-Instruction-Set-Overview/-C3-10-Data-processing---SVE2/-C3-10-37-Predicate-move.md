##### ​C3.10.37 Predicate move

##### C3.10.37 Predicate move

With the `PMOV` (to predicate) instruction, based on the specified element size and immediate index, the selected bits in a vector register are expanded into a predicate register ready to be used as an SVE governing predicate.

With the `PMOV` (to vector) instruction a portion of a bit array is created and can be stored to memory or further processed in registers.

<div>

| Mnemonic | Instruction                | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|----------|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `PMOV`   | Move predicate from vector | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi">PMOV (to predicate)</a> |
|          | Move predicate to vector   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi">PMOV (to vector)</a>          |

Table C3-247 SVE2.1 Predicate move instructions

</div>
