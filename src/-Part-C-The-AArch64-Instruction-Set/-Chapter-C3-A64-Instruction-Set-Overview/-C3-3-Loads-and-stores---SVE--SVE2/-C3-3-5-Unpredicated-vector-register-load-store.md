##### ​C3.3.5 Unpredicated vector register
load/store

##### C3.3.5 Unpredicated vector register load/store

The unpredicated vector register load, LDR, and store, STR, instructions transfer a single vector register from or to memory locations that are specified by a scalar base register plus an immediate index value that is in the range -256 to 255, inclusive. The immediate index value defaults to zero if omitted.

The unpredicated vector register load/store instructions have one supporting addressing mode:

- Scalar base plus immediate index.

For the unpredicated vector register load/store SVE instructions:

- The immediate index value is a vector index, not an element index. The immediate index value is multiplied by the current vector register length in bytes.

- The data transfer is performed as a contiguous stream of byte accesses in ascending element order, without endianness conversion.

- When alignment checking is enabled for loads and stores, the base address must be 16-byte aligned.

<div>

| Mnemonic | Instruction           | See                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `LDR`    | Load vector register  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-442-LDR--vector-?lang=en#isa_ldr_z_bi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-442-LDR--vector-?lang=en#isa_ldr_z_bi">LDR (vector)</a> |
| `STR`    | Store vector register | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-789-STR--vector-?lang=en#isa_str_z_bi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-789-STR--vector-?lang=en#isa_str_z_bi">STR (vector)</a> |

Table C3-70 Unpredicated vector register load/store

</div>
