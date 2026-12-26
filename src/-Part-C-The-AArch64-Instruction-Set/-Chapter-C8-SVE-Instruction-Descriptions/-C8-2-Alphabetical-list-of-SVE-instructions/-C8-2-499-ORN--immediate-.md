##### ​C8.2.499
ORN (immediate)

##### C8.2.499 ORN (immediate)

Bitwise inclusive OR with inverted immediate (unpredicated)

This instruction performs a bitwise inclusive OR between an inverted immediate and each 64-bit element of the source vector, and destructively places the results in the corresponding elements of the source vector. The immediate is a 64-bit value consisting of a single run of ones or zeros repeating every 2, 4, 8, 16, 32, or 64 bits. This instruction is unpredicated.

This is a pseudo-instruction of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi">ORR (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi">ORR (immediate)</a>.
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi">ORR (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a591?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a591" />

</div>

###### Encoding

<div>

    ORN  <Zdn>.<T>, <Zdn>.<T>, #<const>

</div>

is equivalent to

<div>

    ORR  <Zdn>.<T>, <Zdn>.<T>, #(-<const> - 1)

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_orn_orr_z_zi_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_orn_orr_z_zi_t__12">​</a>

Is the size specifier, encoded in “imm13”:

| **imm13**       | **\<T\>**  |
|-----------------|------------|
| `0xxxxxx0xxxxx` | `S`        |
| `0xxxxxx10xxxx` | `H`        |
| `0xxxxxx110xxx` | `B`        |
| `0xxxxxx1110xx` | `B`        |
| `0xxxxxx11110x` | `B`        |
| `0xxxxxx11111x` | `RESERVED` |
| `1xxxxxxxxxxxx` | `D`        |

<!-- -->

\<const\>  
<a href="" id="isa_orn_orr_z_zi_const">​</a>

Is a 64, 32, 16, or 8-bit bitmask consisting of replicated 2, 4, 8, 16, 32, or 64-bit fields, each field containing a rotated run of nonzero bits, encoded in the “imm13” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi">ORR (immediate)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-505-ORR--immediate-?lang=en#isa_orr_z_zi">ORR (immediate)</a> gives the operational information for this instruction.
