##### ​C8.2.473 MOV
(scalar, unpredicated)

##### C8.2.473 MOV (scalar, unpredicated)

Move general-purpose register to vector elements (unpredicated)

This instruction unconditionally broadcasts the general-purpose scalar source register into each element of the destination vector. This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r">DUP (scalar)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r">DUP (scalar)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r">DUP (scalar)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2dd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2dd" />

</div>

###### Encoding for the 8-bit variant

Applies when `(size == '00')`

<div>

    MOV  <Zd>.B, <Wn|WSP>

</div>

is equivalent to

<div>

    DUP  <Zd>.B, <Wn|WSP>

</div>

and is always the preferred disassembly.

###### Encoding for the 16-bit variant

Applies when `(size == '01')`

<div>

    MOV  <Zd>.H, <Wn|WSP>

</div>

is equivalent to

<div>

    DUP  <Zd>.H, <Wn|WSP>

</div>

and is always the preferred disassembly.

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    MOV  <Zd>.S, <Wn|WSP>

</div>

is equivalent to

<div>

    DUP  <Zd>.S, <Wn|WSP>

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    MOV  <Zd>.D, <Xn|SP>

</div>

is equivalent to

<div>

    DUP  <Zd>.D, <Xn|SP>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_dup_z_r_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_mov_dup_z_r_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_mov_dup_z_r_xnsp__2">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r">DUP (scalar)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-132-DUP--scalar-?lang=en#isa_dup_z_r">DUP (scalar)</a> gives the operational information for this instruction.
