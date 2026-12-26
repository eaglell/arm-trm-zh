##### ​C3.10.6 Unary narrowing operations

##### C3.10.6 Unary narrowing operations

The unary narrowing instructions are unpredicated and do not write to the source register. The instructions read elements from the source vector and saturate each value to the half-width destination element size. The instructions place the narrow results in one of the following:

- The overlapped even-numbered (bottom) half-width elements. The odd-numbered elements are set to zero.

- The overlapped odd-numbered (top) half-width elements. The even-numbered elements are unchanged.

Non-saturating (truncating) conversions can be performed using SVE instructions such as shifts, masks, and permutes.

<div>

| Mnemonic  | Instruction                                                   | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------|---------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `SQXTNB`  | Signed saturating extract narrow (bottom)                     | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-694-SQXTNB?lang=en#isa_sqxtnb_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-694-SQXTNB?lang=en#isa_sqxtnb_z_zz">SQXTNB</a>      |
| `SQXTNT`  | Signed saturating extract narrow (top)                        | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-695-SQXTNT?lang=en#isa_sqxtnt_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-695-SQXTNT?lang=en#isa_sqxtnt_z_zz">SQXTNT</a>      |
| `SQXTUNB` | Signed saturating extract narrow to unsigned integer (bottom) | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-696-SQXTUNB?lang=en#isa_sqxtunb_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-696-SQXTUNB?lang=en#isa_sqxtunb_z_zz">SQXTUNB</a> |
| `SQXTUNT` | Signed saturating extract narrow to unsigned integer (top)    | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-697-SQXTUNT?lang=en#isa_sqxtunt_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-697-SQXTUNT?lang=en#isa_sqxtunt_z_zz">SQXTUNT</a> |
| `UQXTNB`  | Unsigned saturating extract narrow (bottom)                   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-898-UQXTNB?lang=en#isa_uqxtnb_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-898-UQXTNB?lang=en#isa_uqxtnb_z_zz">UQXTNB</a>      |
| `UQXTNT`  | Unsigned saturating extract narrow (top)                      | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-899-UQXTNT?lang=en#isa_uqxtnt_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-899-UQXTNT?lang=en#isa_uqxtnt_z_zz">UQXTNT</a>      |

Table C3-198 Unary narrowing instructions

</div>
