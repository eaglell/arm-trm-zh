##### ​C8.2.470
MOV (scalar, predicated)

##### C8.2.470 MOV (scalar, predicated)

Move general-purpose register to vector elements (predicated)

This instruction moves the general-purpose scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r">CPY (scalar)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r">CPY (scalar)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r">CPY (scalar)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aea4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aea4" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00')`

<div>

    MOV  <Zd>.B, <Pg>/M, <Wn|WSP>

</div>

is equivalent to

<div>

    CPY  <Zd>.B, <Pg>/M, <Wn|WSP>

</div>

and is always the preferred disassembly.

###### Encoding for the 16-bit variant

Applies when `(size == '01')`

<div>

    MOV  <Zd>.H, <Pg>/M, <Wn|WSP>

</div>

is equivalent to

<div>

    CPY  <Zd>.H, <Pg>/M, <Wn|WSP>

</div>

and is always the preferred disassembly.

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    MOV  <Zd>.S, <Pg>/M, <Wn|WSP>

</div>

is equivalent to

<div>

    CPY  <Zd>.S, <Pg>/M, <Wn|WSP>

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    MOV  <Zd>.D, <Pg>/M, <Xn|SP>

</div>

is equivalent to

<div>

    CPY  <Zd>.D, <Pg>/M, <Xn|SP>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_cpy_z_p_r_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_mov_cpy_z_p_r_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_mov_cpy_z_p_r_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_mov_cpy_z_p_r_xnsp__2">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r">CPY (scalar)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-124-CPY--scalar-?lang=en#isa_cpy_z_p_r">CPY (scalar)</a> gives the operational information for this instruction.
