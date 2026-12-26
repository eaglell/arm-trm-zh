##### ​C9.2.175
MOV (vector to tile, four registers)

##### C9.2.175 MOV (vector to tile, four registers)

Move Z four-vector operand to ZA four-slice operand

This instruction operates on a horizontal or vertical ZA four-slice operand within a ZA tile of the specified element size.

The first slice of the four-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 4, modulo the number of slices in the tile.

The immediate offset is a multiple of 4 in the range 0 to the number of elements in a 128-bit vector segment minus 4.

This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z">MOVA (vector to tile, four registers)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z">MOVA (vector to tile, four registers)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z">MOVA (vector to tile, four registers)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_8_bit">8-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_32_bit">32-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-175-MOV--vector-to-tile--four-registers-?lang=en#isa_mov_mova_za4_z_iclass_64_bit">64-bit</a>

###### 8-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c8a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c8a" />

</div>

###### Encoding for the 8-bit variant

<div>

    MOV  ZA0<HV>.B[<Ws>, <offs1>:<offs4>], { <Zn1>.B-<Zn4>.B }

</div>

is equivalent to

<div>

    MOVA  ZA0<HV>.B[<Ws>, <offs1>:<offs4>], { <Zn1>.B-<Zn4>.B }

</div>

and is always the preferred disassembly.

###### 16-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af83?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af83" />

</div>

###### Encoding for the 16-bit variant

<div>

    MOV  <ZAd><HV>.H[<Ws>, <offs1>:<offs4>], { <Zn1>.H-<Zn4>.H }

</div>

is equivalent to

<div>

    MOVA  <ZAd><HV>.H[<Ws>, <offs1>:<offs4>], { <Zn1>.H-<Zn4>.H }

</div>

and is always the preferred disassembly.

###### 32-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d94?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d94" />

</div>

###### Encoding for the 32-bit variant

<div>

    MOV  <ZAd><HV>.S[<Ws>, <offs1>:<offs4>], { <Zn1>.S-<Zn4>.S }

</div>

is equivalent to

<div>

    MOVA  <ZAd><HV>.S[<Ws>, <offs1>:<offs4>], { <Zn1>.S-<Zn4>.S }

</div>

and is always the preferred disassembly.

###### 64-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1d4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1d4" />

</div>

###### Encoding for the 64-bit variant

<div>

    MOV  <ZAd><HV>.D[<Ws>, <offs1>:<offs4>], { <Zn1>.D-<Zn4>.D }

</div>

is equivalent to

<div>

    MOVA  <ZAd><HV>.D[<Ws>, <offs1>:<offs4>], { <Zn1>.D-<Zn4>.D }

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<HV\>  
<a href="" id="isa_mov_mova_za4_z_hv__6">​</a>

Is the horizontal or vertical slice indicator, encoded in “V”:

| **V** | **\<HV\>** |
|-------|------------|
| `0`   | `H`        |
| `1`   | `V`        |

<!-- -->

\<Ws\>  
<a href="" id="isa_mov_mova_za4_z_ws__3">​</a>

Is the 32-bit name of the slice index register W12-W15, encoded as “Rs” plus 12.

<!-- -->

\<offs1\>  
<a href="" id="isa_mov_mova_za4_z_offs1__9">​</a>

For the “8-bit” variant: is the first slice index offset, encoded as “o2” times 4.

<a href="" id="isa_mov_mova_za4_z_offs1__10">​</a>

For the “16-bit” variant: is the first slice index offset, encoded as “o1” times 4.

<a href="" id="isa_mov_mova_za4_z_offs1__6">​</a>

For the “32-bit” and “64-bit” variants: is the first slice index offset, with implicit value 0.

<!-- -->

\<offs4\>  
<a href="" id="isa_mov_mova_za4_z_offs4__3">​</a>

For the “8-bit” variant: is the fourth slice index offset, encoded as “o2” times 4 plus 3.

<a href="" id="isa_mov_mova_za4_z_offs4__5">​</a>

For the “16-bit” variant: is the fourth slice index offset, encoded as “o1” times 4 plus 3.

<a href="" id="isa_mov_mova_za4_z_offs4__4">​</a>

For the “32-bit” and “64-bit” variants: is the fourth slice index offset, with implicit value 3.

<!-- -->

\<Zn1\>  
<a href="" id="isa_mov_mova_za4_z_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn4\>  
<a href="" id="isa_mov_mova_za4_z_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<ZAd\>  
<a href="" id="isa_mov_mova_za4_z_zad__0to1">​</a>

For the “16-bit” variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mov_mova_za4_z_zad__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mov_mova_za4_z_zad__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the “ZAd” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z">MOVA (vector to tile, four registers)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-185-MOVA--vector-to-tile--four-registers-?lang=en#isa_mova_za4_z">MOVA (vector to tile, four registers)</a> gives the operational information for this instruction.
