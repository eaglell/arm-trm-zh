##### ​C3.9.2 SVE Vector address
calculation

##### C3.9.2 SVE Vector address calculation

The Vector address calculation instructions calculate vectors of addresses and addresses of vectors. This includes instructions to add a multiple of the current vector length or predicate register length, in bytes, to a general-purpose register.

The `ADR` instruction is an integer arithmetic operation that is used to calculate a vector of 64-bit or 32-bit addresses.

The `ADR` destination vector elements are calculated by the addition of the corresponding elements in the source vectors, with an optional sign or zero extension and optional bitwise left shift of 1-3 bits applied to the final operands. This can be considered as the addition of a vector base and a scaled vector index.

The `ADR` instruction calculates a vector of 32-bit addresses by the addition of a 32-bit base and a scaled 32-bit unsigned index. The ADR instruction calculates a vector of 64-bit addresses by one of:

- Addition of a 64-bit base and a scaled 64-bit unsigned index.

- Addition of a 64-bit base and a scaled, zero-extended 32-bit index.

- Addition of a 64-bit base and a scaled, sign-extended 32-bit index.

<div>

| Mnemonic | Instruction                                                | See                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|----------|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ADDPL`  | Add multiple of predicate register size to scalar register | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-10-ADDPL?lang=en#isa_addpl_r_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-10-ADDPL?lang=en#isa_addpl_r_ri">ADDPL</a> |
| `ADDVL`  | Add multiple of vector register size to scalar register    | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-16-ADDVL?lang=en#isa_addvl_r_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-16-ADDVL?lang=en#isa_addvl_r_ri">ADDVL</a> |
| `ADR`    | Calculate vector address                                   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-17-ADR?lang=en#isa_adr_z_az" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-17-ADR?lang=en#isa_adr_z_az">ADR</a>           |
| `RDVL`   | Read multiple of vector register size to scalar register   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-550-RDVL?lang=en#isa_rdvl_r_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-550-RDVL?lang=en#isa_rdvl_r_i">RDVL</a>      |

Table C3-162 Vector address calculation instructions

</div>
