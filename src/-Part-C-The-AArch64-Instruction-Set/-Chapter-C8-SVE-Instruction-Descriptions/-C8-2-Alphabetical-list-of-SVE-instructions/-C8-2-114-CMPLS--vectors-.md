##### ​C8.2.114
CMPLS (vectors)

##### C8.2.114 CMPLS (vectors)

Compare unsigned lower than or same as vector, setting the condition flags

This instruction compares Active unsigned integer elements in the first source vector being lower than or the same as the corresponding unsigned elements in the second source vector, and places the boolean results of the comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This is a pseudo-instruction of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz">CMP&lt;cc&gt; (vectors)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz">CMP&lt;cc&gt; (vectors)</a>.
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz">CMP&lt;cc&gt; (vectors)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Higher or same

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acc3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acc3" />

</div>

###### Encoding

<div>

    CMPLS  <Pd>.<T>, <Pg>/Z, <Zm>.<T>, <Zn>.<T>

</div>

is equivalent to

<div>

    CMPHS  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_cmpls_cmpeq_p_p_zz_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_cmpls_cmpeq_p_p_zz_t__25">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_cmpls_cmpeq_p_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_cmpls_cmpeq_p_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_cmpls_cmpeq_p_p_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz">CMP&lt;cc&gt; (vectors)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz">CMP&lt;cc&gt; (vectors)</a> gives the operational information for this instruction.
