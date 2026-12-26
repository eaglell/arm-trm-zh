##### ​C3.4.1 Array vector/table load and
store

##### C3.4.1 Array vector/table load and store

These instructions transfer data between the ZA array vector or the ZT0 registers and memory.

These instructions are performed as contiguous byte accesses, with no endian conversion and no guarantee of single-copy atomicity larger than a byte.

<div>

| Mnemonic | Instruction           | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|----------|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `LDR`    | Load ZA array vector  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-157-LDR--array-vector-?lang=en#isa_ldr_za_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-157-LDR--array-vector-?lang=en#isa_ldr_za_ri">LDR (array vector)</a> |
|          | Load ZT0 register     | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-158-LDR--table-?lang=en#isa_ldr_zt_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-158-LDR--table-?lang=en#isa_ldr_zt_br">LDR (table)</a>                      |
| `STR`    | Store ZA array vector | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-270-STR--array-vector-?lang=en#isa_str_za_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-270-STR--array-vector-?lang=en#isa_str_za_ri">STR (array vector)</a> |
|          | Store ZT0 register    | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-271-STR--table-?lang=en#isa_str_zt_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-271-STR--table-?lang=en#isa_str_zt_br">STR (table)</a>                      |

Table C3-73 SME array vector/table load and store

</div>
