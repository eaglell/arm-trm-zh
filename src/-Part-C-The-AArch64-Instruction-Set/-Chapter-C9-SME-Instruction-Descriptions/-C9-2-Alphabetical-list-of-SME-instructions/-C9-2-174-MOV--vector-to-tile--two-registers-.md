##### ​C9.2.174
MOV (vector to tile, two registers)

##### C9.2.174 MOV (vector to tile, two registers)

Move Z two-vector operand to ZA two-slice operand

This instruction operates on a horizontal or vertical ZA two-slice operand within a ZA tile of the specified element size.

The first slice of the two-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 2, modulo the number of slices in the tile.

The immediate offset is a multiple of 2 in the range 0 to the number of elements in a 128-bit vector segment minus 2.

This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z">MOVA (vector to tile, two registers)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z">MOVA (vector to tile, two registers)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z">MOVA (vector to tile, two registers)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_8_bit">8-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_32_bit">32-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-174-MOV--vector-to-tile--two-registers-?lang=en#isa_mov_mova_za2_z_iclass_64_bit">64-bit</a>

###### 8-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e7c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e7c" />

</div>

###### Encoding for the 8-bit variant

<div>

    MOV  ZA0<HV>.B[<Ws>, <offs1>:<offs2>], { <Zn1>.B-<Zn2>.B }

</div>

is equivalent to

<div>

    MOVA  ZA0<HV>.B[<Ws>, <offs1>:<offs2>], { <Zn1>.B-<Zn2>.B }

</div>

and is always the preferred disassembly.

###### 16-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b32a?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b32a" />

</div>

###### Encoding for the 16-bit variant

<div>

    MOV  <ZAd><HV>.H[<Ws>, <offs1>:<offs2>], { <Zn1>.H-<Zn2>.H }

</div>

is equivalent to

<div>

    MOVA  <ZAd><HV>.H[<Ws>, <offs1>:<offs2>], { <Zn1>.H-<Zn2>.H }

</div>

and is always the preferred disassembly.

###### 32-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bd6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bd6" />

</div>

###### Encoding for the 32-bit variant

<div>

    MOV  <ZAd><HV>.S[<Ws>, <offs1>:<offs2>], { <Zn1>.S-<Zn2>.S }

</div>

is equivalent to

<div>

    MOVA  <ZAd><HV>.S[<Ws>, <offs1>:<offs2>], { <Zn1>.S-<Zn2>.S }

</div>

and is always the preferred disassembly.

###### 64-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e91?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e91" />

</div>

###### Encoding for the 64-bit variant

<div>

    MOV  <ZAd><HV>.D[<Ws>, <offs1>:<offs2>], { <Zn1>.D-<Zn2>.D }

</div>

is equivalent to

<div>

    MOVA  <ZAd><HV>.D[<Ws>, <offs1>:<offs2>], { <Zn1>.D-<Zn2>.D }

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<HV\>  
<a href="" id="isa_mov_mova_za2_z_hv__5">​</a>

Is the horizontal or vertical slice indicator, encoded in “V”:

| **V** | **\<HV\>** |
|-------|------------|
| `0`   | `H`        |
| `1`   | `V`        |

<!-- -->

\<Ws\>  
<a href="" id="isa_mov_mova_za2_z_ws__3">​</a>

Is the 32-bit name of the slice index register W12-W15, encoded as “Rs” plus 12.

<!-- -->

\<offs1\>  
<a href="" id="isa_mov_mova_za2_z_offs1__5">​</a>

For the “8-bit” variant: is the first slice index offset, encoded as “o3” times 2.

<a href="" id="isa_mov_mova_za2_z_offs1__7">​</a>

For the “16-bit” variant: is the first slice index offset, encoded as “o2” times 2.

<a href="" id="isa_mov_mova_za2_z_offs1__8">​</a>

For the “32-bit” variant: is the first slice index offset, encoded as “o1” times 2.

<a href="" id="isa_mov_mova_za2_z_offs1__6">​</a>

For the “64-bit” variant: is the first slice index offset, with implicit value 0.

<!-- -->

\<offs2\>  
<a href="" id="isa_mov_mova_za2_z_offs2__3">​</a>

For the “8-bit” variant: is the second slice index offset, encoded as “o3” times 2 plus 1.

<a href="" id="isa_mov_mova_za2_z_offs2__5">​</a>

For the “16-bit” variant: is the second slice index offset, encoded as “o2” times 2 plus 1.

<a href="" id="isa_mov_mova_za2_z_offs2__6">​</a>

For the “32-bit” variant: is the second slice index offset, encoded as “o1” times 2 plus 1.

<a href="" id="isa_mov_mova_za2_z_offs2__4">​</a>

For the “64-bit” variant: is the second slice index offset, with implicit value 1.

<!-- -->

\<Zn1\>  
<a href="" id="isa_mov_mova_za2_z_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_mov_mova_za2_z_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<ZAd\>  
<a href="" id="isa_mov_mova_za2_z_zad__0to1">​</a>

For the “16-bit” variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mov_mova_za2_z_zad__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mov_mova_za2_z_zad__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the “ZAd” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z">MOVA (vector to tile, two registers)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-184-MOVA--vector-to-tile--two-registers-?lang=en#isa_mova_za2_z">MOVA (vector to tile, two registers)</a> gives the operational information for this instruction.
