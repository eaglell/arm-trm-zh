##### ​C3.10.20 Vector permutation

##### C3.10.20 Vector permutation

The vector concatenation instructions `EXT` and `SPLICE` have constructive versions that are introduced in SVE2 that preserve both of the source operands. In the constructive versions of the instruction, only the first source vector register number is encoded, which requires the source vectors to be in consecutively numbered registers (modulo 32).

The `EXPAND` instruction copies the lowest numbered source vector elements to Active elements of the destination vector, this complements the `COMPACT` instruction.

For more information see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-9-Data-processing---SVE/-C3-9-8-SVE-Move-operations?lang=en#tbl_sve_permute_shuffle_instrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-9-Data-processing---SVE/-C3-9-8-SVE-Move-operations?lang=en#tbl_sve_permute_shuffle_instrs">Table C3-187</a>.

<div>

| Mnemonic  | Instruction                                            | See                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-----------|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `COMPACT` | Copy Active vector elements to lower-numbered elements | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-121-COMPACT?lang=en#isa_compact_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-121-COMPACT?lang=en#isa_compact_z_p_z">COMPACT</a> |
| `EXPAND`  | Copy lower-numbered vector elements to Active elements | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-147-EXPAND?lang=en#isa_expand_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-147-EXPAND?lang=en#isa_expand_z_p_z">EXPAND</a>      |
| `EXT`     | Extract vector from pair of vectors                    | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-148-EXT?lang=en#isa_ext_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-148-EXT?lang=en#isa_ext_z_zi">EXT</a>                       |
| `SPLICE`  | Splice two vectors under predicate control             | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-621-SPLICE?lang=en#isa_splice_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-621-SPLICE?lang=en#isa_splice_z_p_zz">SPLICE</a>    |

Table C3-221 Vector permutation instructions

</div>
