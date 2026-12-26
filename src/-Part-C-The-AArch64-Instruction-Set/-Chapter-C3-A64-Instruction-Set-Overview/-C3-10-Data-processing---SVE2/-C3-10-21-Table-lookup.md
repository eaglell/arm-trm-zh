##### ​C3.10.21 Table lookup

##### C3.10.21 Table lookup

###### C3.10.21.1 Extended table lookup permute

The SVE2 extended table lookup instructions, `TBL` and `TBX` enable the construction of table lookups or programmable vector permutes where the table consists of two or more vector registers.

Because the index values can select any element in a vector, the instructions are not naturally vector length agnostic.

<div>

| Mnemonic | Instruction                                                    | See                                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------|----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `TBL`    | Programmable table lookup in one or two vector table (zeroing) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-804-TBL?lang=en#isa_tbl_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-804-TBL?lang=en#isa_tbl_z_zz">TBL</a> |
| `TBX`    | Programmable table lookup in single vector table (merging)     | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-806-TBX?lang=en#isa_tbx_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-806-TBX?lang=en#isa_tbx_z_zz">TBX</a> |

Table C3-222 Extended table lookup instructions

</div>

###### C3.10.21.2 Lookup table

Copy indexed elements from the first source vector(s) to the destination vector, using packed indices from a portion of the second source vector.

<div>

| Mnemonic | Instruction                                             | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|----------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `LUTI2`  | Lookup table read with 2-bit indexes (8-bit and 16-bit) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-455-LUTI2--8-bit-and-16-bit-?lang=en#isa_luti2_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-455-LUTI2--8-bit-and-16-bit-?lang=en#isa_luti2_z_zz">LUTI2 (8-bit and 16-bit)</a> |
| `LUTI4`  | Lookup table read with 4-bit indexes (8-bit and 16-bit) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-456-LUTI4--8-bit-and-16-bit-?lang=en#isa_luti4_z_zz">LUTI4 (8-bit and 16-bit)</a> |
| `LUTI6`  | Lookup table read with 6-bit indexes (8-bit)            | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-458-LUTI6--8-bit-?lang=en#isa_luti6_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-458-LUTI6--8-bit-?lang=en#isa_luti6_z_zzz">LUTI6 (8-bit)</a>                                |
|          | Lookup table read with 6-bit indexes (16-bit)           | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-457-LUTI6--16-bit-?lang=en#isa_luti6_z_z2zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-457-LUTI6--16-bit-?lang=en#isa_luti6_z_z2zz">LUTI6 (16-bit)</a>                           |

Table C3-223 SVE2 lookup table instructions

</div>
