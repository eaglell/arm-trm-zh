##### ​C8.2.248
FMOV (zero, predicated)

##### C8.2.248 FMOV (zero, predicated)

Move floating-point +0.0 to vector elements (predicated)

This instruction moves floating-point constant +0.0 to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is a pseudo-instruction of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i">CPY (immediate, merging)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i">CPY (immediate, merging)</a>.
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i">CPY (immediate, merging)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aba6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aba6" />

</div>

###### Encoding

<div>

    FMOV  <Zd>.<T>, <Pg>/M, #0.0

</div>

is equivalent to

<div>

    CPY  <Zd>.<T>, <Pg>/M, #0

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fmov_cpy_z_p_i_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fmov_cpy_z_p_i_t__104">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fmov_cpy_z_p_i_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i">CPY (immediate, merging)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-123-CPY--immediate--merging-?lang=en#isa_cpy_z_p_i">CPY (immediate, merging)</a> gives the operational information for this instruction.
