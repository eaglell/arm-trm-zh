##### ​C3.2.18 Memory Tagging
instructions

##### C3.2.18 Memory Tagging instructions

###### C3.2.18.1 Tag load

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_tag_load_instrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_tag_load_instrs">Table C3-56</a> shows the Memory Tagging Extension Tag load instructions.

<div>

| Mnemonic | Instruction         | See                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `LDG`    | Load Allocation Tag | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-209-LDG?lang=en#isa_ldg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-209-LDG?lang=en#isa_ldg">LDG</a> |

Table C3-56 Tag load instructions

</div>

###### C3.2.18.2 Tag store

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_tag_store_instrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_tag_store_instrs">Table C3-57</a> shows the Memory Tagging Extension Tag store instructions.

If the address is not a multiple of a Tag Granule then these instructions generate an Alignment Fault.

Also see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a>.

<div>

| Mnemonic | Instruction           | See                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|----------|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ST2G`   | Store Allocation Tags | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-385-ST2G?lang=en#isa_st2g" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-385-ST2G?lang=en#isa_st2g">ST2G</a> |
| `STG`    | Store Allocation Tag  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-399-STG?lang=en#isa_stg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-399-STG?lang=en#isa_stg">STG</a>      |

Table C3-57 Tag store instructions

</div>

###### C3.2.18.3 Tag and Data store

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_tag_and_data_store_instrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_tag_and_data_store_instrs">Table C3-58</a> shows the Memory Tagging Extension Tag and Data store instructions.

If the address is not a multiple of a Tag Granule then these instructions generate an Alignment Fault.

Also see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-19-Memory-Copy-and-Memory-Set-instructions?lang=en#tbl_cegefijbj5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-19-Memory-Copy-and-Memory-Set-instructions?lang=en#tbl_cegefijbj5">Table C3-62</a>.

<div>

| Mnemonic | Instruction                                | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|----------|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `STGP`   | Store Allocation Tag and pair of registers | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-401-STGP?lang=en#isa_stgp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-401-STGP?lang=en#isa_stgp">STGP</a>      |
| `STZ2G`  | Store Allocation Tags, zeroing             | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-458-STZ2G?lang=en#isa_stz2g" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-458-STZ2G?lang=en#isa_stz2g">STZ2G</a> |
| `STZG`   | Store Allocation Tag, zeroing              | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-459-STZG?lang=en#isa_stzg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-459-STZG?lang=en#isa_stzg">STZG</a>      |

Table C3-58 Tag and Data store instructions

</div>

###### C3.2.18.4 Bulk Allocation tag access

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_bulk_tag_access_instrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-18-Memory-Tagging-instructions?lang=en#tbl_bulk_tag_access_instrs">Table C3-59</a> shows the Memory Tagging Extension Bulk Allocation tag access instructions.

<div>

| Mnemonic | Instruction                            | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|----------|----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `LDGM`   | Load tag multiple                      | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-210-LDGM?lang=en#isa_ldgm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-210-LDGM?lang=en#isa_ldgm">LDGM</a>      |
| `STGM`   | Store Allocation Tag multiple          | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-400-STGM?lang=en#isa_stgm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-400-STGM?lang=en#isa_stgm">STGM</a>      |
| `STZGM`  | Store Allocation Tag and zero multiple | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-460-STZGM?lang=en#isa_stzgm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-460-STZGM?lang=en#isa_stzgm">STZGM</a> |

Table C3-59 Bulk Allocation tag access instructions

</div>
