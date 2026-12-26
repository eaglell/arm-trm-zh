##### ​C8.2.471
MOV (SIMD&FP scalar, predicated)

##### C8.2.471 MOV (SIMD&FP scalar, predicated)

Move SIMD&FP scalar register to vector elements (predicated)

This instruction moves the SIMD & floating-point scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v">CPY (SIMD&amp;FP scalar)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v">CPY (SIMD&amp;FP scalar)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v">CPY (SIMD&amp;FP scalar)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae98?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae98" />

</div>

###### Encoding

<div>

    MOV  <Zd>.<T>, <Pg>/M, <V><n>

</div>

is equivalent to

<div>

    CPY  <Zd>.<T>, <Pg>/M, <V><n>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_cpy_z_p_v_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_mov_cpy_z_p_v_t__30">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_mov_cpy_z_p_v_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<V\>  
<a href="" id="isa_mov_cpy_z_p_v_v__3">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<n\>  
<a href="" id="isa_mov_cpy_z_p_v_n__4">​</a>

Is the number \[0-31\] of the source SIMD&FP register, encoded in the “Vn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v">CPY (SIMD&amp;FP scalar)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-125-CPY--SIMD-FP-scalar-?lang=en#isa_cpy_z_p_v">CPY (SIMD&amp;FP scalar)</a> gives the operational information for this instruction.
