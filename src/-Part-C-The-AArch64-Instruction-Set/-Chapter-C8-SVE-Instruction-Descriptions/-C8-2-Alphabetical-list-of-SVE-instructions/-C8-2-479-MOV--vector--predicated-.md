##### ​C8.2.479
MOV (vector, predicated)

##### C8.2.479 MOV (vector, predicated)

Move vector elements (predicated)

This instruction moves elements from the source vector to the corresponding elements of the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz">SEL (vectors)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz">SEL (vectors)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz">SEL (vectors)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89836?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89836" />

</div>

###### Encoding

<div>

    MOV  <Zd>.<T>, <Pv>/M, <Zn>.<T>

</div>

is equivalent to

<div>

    SEL  <Zd>.<T>, <Pv>, <Zn>.<T>, <Zd>.<T>

</div>

and is the preferred disassembly when `Zd == Zm`.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_sel_z_p_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_mov_sel_z_p_zz_t__84">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pv\>  
<a href="" id="isa_mov_sel_z_p_zz_pv">​</a>

Is the name of the vector select predicate register, encoded in the “Pv” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_mov_sel_z_p_zz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz">SEL (vectors)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-586-SEL--vectors-?lang=en#isa_sel_z_p_zz">SEL (vectors)</a> gives the operational information for this instruction.
