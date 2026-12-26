##### ​C9.2.173
MOV (tile to vector, single)

##### C9.2.173 MOV (tile to vector, single)

Move ZA tile slice to Z vector

This instruction operates on individual horizontal or vertical slices within a named ZA tile of the specified element size. The slice number within the tile is selected by the sum of the slice index register and immediate offset, modulo the number of such elements in a vector. The immediate offset is in the range 0 to the number of elements in a 128-bit vector segment minus 1. Inactive elements in the destination vector remain unmodified.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza">MOVA (tile to vector, single)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza">MOVA (tile to vector, single)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza">MOVA (tile to vector, single)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

It has encodings from 5 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_8_bit">8-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_32_bit">32-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_64_bit">64-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_128_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-173-MOV--tile-to-vector--single-?lang=en#isa_mov_mova_z_p_rza_iclass_128_bit">128-bit</a>

###### 8-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fe8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fe8" />

</div>

###### Encoding for the 8-bit variant

<div>

    MOV  <Zd>.B, <Pg>/M, ZA0<HV>.B[<Ws>, <offs>]

</div>

is equivalent to

<div>

    MOVA  <Zd>.B, <Pg>/M, ZA0<HV>.B[<Ws>, <offs>]

</div>

and is always the preferred disassembly.

###### 16-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4ee?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4ee" />

</div>

###### Encoding for the 16-bit variant

<div>

    MOV  <Zd>.H, <Pg>/M, <ZAn><HV>.H[<Ws>, <offs>]

</div>

is equivalent to

<div>

    MOVA  <Zd>.H, <Pg>/M, <ZAn><HV>.H[<Ws>, <offs>]

</div>

and is always the preferred disassembly.

###### 32-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa6b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa6b" />

</div>

###### Encoding for the 32-bit variant

<div>

    MOV  <Zd>.S, <Pg>/M, <ZAn><HV>.S[<Ws>, <offs>]

</div>

is equivalent to

<div>

    MOVA  <Zd>.S, <Pg>/M, <ZAn><HV>.S[<Ws>, <offs>]

</div>

and is always the preferred disassembly.

###### 64-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5be?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5be" />

</div>

###### Encoding for the 64-bit variant

<div>

    MOV  <Zd>.D, <Pg>/M, <ZAn><HV>.D[<Ws>, <offs>]

</div>

is equivalent to

<div>

    MOVA  <Zd>.D, <Pg>/M, <ZAn><HV>.D[<Ws>, <offs>]

</div>

and is always the preferred disassembly.

###### 128-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f04?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f04" />

</div>

###### Encoding for the 128-bit variant

<div>

    MOV  <Zd>.Q, <Pg>/M, <ZAn><HV>.Q[<Ws>, <offs>]

</div>

is equivalent to

<div>

    MOVA  <Zd>.Q, <Pg>/M, <ZAn><HV>.Q[<Ws>, <offs>]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_mova_z_p_rza_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_mov_mova_z_p_rza_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<HV\>  
<a href="" id="isa_mov_mova_z_p_rza_hv__4">​</a>

Is the horizontal or vertical slice indicator, encoded in “V”:

| **V** | **\<HV\>** |
|-------|------------|
| `0`   | `H`        |
| `1`   | `V`        |

<!-- -->

\<Ws\>  
<a href="" id="isa_mov_mova_z_p_rza_ws__3">​</a>

Is the 32-bit name of the slice index register W12-W15, encoded as “Rs” plus 12.

<!-- -->

\<offs\>  
<a href="" id="isa_mov_mova_z_p_rza_offs__2">​</a>

For the “8-bit” variant: is the slice index offset, in the range 0 to 15, encoded in the “o4” field.

<a href="" id="isa_mov_mova_z_p_rza_offs__4">​</a>

For the “16-bit” variant: is the slice index offset, in the range 0 to 7, encoded in the “o3” field.

<a href="" id="isa_mov_mova_z_p_rza_offs__6">​</a>

For the “32-bit” variant: is the slice index offset, in the range 0 to 3, encoded in the “o2” field.

<a href="" id="isa_mov_mova_z_p_rza_offs__3">​</a>

For the “64-bit” variant: is the slice index offset, in the range 0 to 1, encoded in the “o1” field.

<a href="" id="isa_mov_mova_z_p_rza_offs__5">​</a>

For the “128-bit” variant: is the slice index offset, with implicit value 0.

<!-- -->

\<ZAn\>  
<a href="" id="isa_mov_mova_z_p_rza_zan__0to1">​</a>

For the “16-bit” variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_mov_mova_z_p_rza_zan__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_mov_mova_z_p_rza_zan__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_mov_mova_z_p_rza_zan__0tof">​</a>

For the “128-bit” variant: is the name of the ZA tile ZA0-ZA15 to be accessed, encoded in the “ZAn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza">MOVA (tile to vector, single)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-183-MOVA--tile-to-vector--single-?lang=en#isa_mova_z_p_rza">MOVA (tile to vector, single)</a> gives the operational information for this instruction.
