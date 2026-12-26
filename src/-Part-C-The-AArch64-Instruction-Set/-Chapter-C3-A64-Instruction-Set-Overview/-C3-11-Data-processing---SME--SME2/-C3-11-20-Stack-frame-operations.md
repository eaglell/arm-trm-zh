##### ​C3.11.20 Stack frame operations

##### C3.11.20 Stack frame operations

Multiply the Streaming SVE vector register size in bytes by an immediate and add the result to the destination general-purpose register or current stack pointer. `RDSVL` only places the result in the destination general-purpose register without addition.

<div>

| Mnemonic | Instruction                                                              | See                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|--------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ADDSPL` | Add multiple of Streaming SVE predicate register size to scalar register | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-6-ADDSPL?lang=en#isa_addspl_r_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-6-ADDSPL?lang=en#isa_addspl_r_ri">ADDSPL</a> |
| `ADDSVL` | Add multiple of Streaming SVE vector register size to scalar register    | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-7-ADDSVL?lang=en#isa_addsvl_r_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-7-ADDSVL?lang=en#isa_addsvl_r_ri">ADDSVL</a> |
| `RDSVL`  | Read multiple of Streaming SVE vector register size to scalar register   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-197-RDSVL?lang=en#isa_rdsvl_r_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-197-RDSVL?lang=en#isa_rdsvl_r_i">RDSVL</a>    |

Table C3-300 SME Stack frame instructions

</div>
