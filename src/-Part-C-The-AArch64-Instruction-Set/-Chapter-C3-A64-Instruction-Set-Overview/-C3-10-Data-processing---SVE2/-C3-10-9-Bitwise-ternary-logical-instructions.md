##### ​C3.10.9 Bitwise ternary logical
instructions

##### C3.10.9 Bitwise ternary logical instructions

The bitwise ternary logical instructions enable complex bit processing codes to be accelerated using multiple bitwise logical operations in a shorter instruction sequence. All of the following operations are supported by the bitwise ternary logical instructions:

- The `BCAX` instruction combines a ternary bitwise clear with an exclusive-OR.

- The `EOR3` instruction provides a ternary exclusive-OR.

- The `XAR` instruction combines an exclusive-OR with rotation by a constant amount.

- The bitwise select instructions, `BSL`, `BSL1N`, `BSL2N`, and `NBSL`, can be used with other bitwise logical instructions to generate all 256 possible bitwise combinations of three input bits using at most three instructions.

The bitwise ternary logical instructions are unpredicated.

<div>

| Mnemonic | Instruction                                        | See                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `BCAX`   | Bitwise clear and exclusive-OR                     | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-40-BCAX?lang=en#isa_bcax_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-40-BCAX?lang=en#isa_bcax_z_zzz">BCAX</a>      |
| `BSL`    | Bitwise select                                     | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-95-BSL?lang=en#isa_bsl_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-95-BSL?lang=en#isa_bsl_z_zzz">BSL</a>           |
| `BSL1N`  | Bitwise select with first input inverted           | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-93-BSL1N?lang=en#isa_bsl1n_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-93-BSL1N?lang=en#isa_bsl1n_z_zzz">BSL1N</a> |
| `BSL2N`  | Bitwise select with second input inverted          | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-94-BSL2N?lang=en#isa_bsl2n_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-94-BSL2N?lang=en#isa_bsl2n_z_zzz">BSL2N</a> |
| `EOR3`   | Bitwise exclusive-OR between three vectors         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-137-EOR3?lang=en#isa_eor3_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-137-EOR3?lang=en#isa_eor3_z_zzz">EOR3</a>    |
| `NBSL`   | Bitwise inverted select                            | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-491-NBSL?lang=en#isa_nbsl_z_zzz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-491-NBSL?lang=en#isa_nbsl_z_zzz">NBSL</a>    |
| `XAR`    | Bitwise exclusive-OR and rotate right by immediate | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-951-XAR?lang=en#isa_xar_z_zzi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-951-XAR?lang=en#isa_xar_z_zzi">XAR</a>         |

Table C3-202 Bitwise ternary logical instructions

</div>
