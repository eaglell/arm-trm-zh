##### ​C9.2.180
MOVA (tile to vector, four registers)

##### C9.2.180 MOVA (tile to vector, four registers)

Move ZA four-slice operand to Z four-vector operand

This instruction operates on a horizontal or vertical ZA four-slice operand within a ZA tile of the specified element size.

The first slice of the four-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 4, modulo the number of slices in the tile.

The immediate offset is a multiple of 4 in the range 0 to the number of elements in a 128-bit vector segment minus 4.

This instruction is unpredicated.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-170-MOV--tile-to-vector--four-registers-?lang=en#isa_mov_mova_mz4_za" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-170-MOV--tile-to-vector--four-registers-?lang=en#isa_mov_mova_mz4_za">MOV (tile to vector, four registers)</a>.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_8_bit">8-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_32_bit">32-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-180-MOVA--tile-to-vector--four-registers-?lang=en#isa_mova_mz4_za_iclass_64_bit">64-bit</a>

###### 8-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a034?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a034" />

</div>

###### Encoding

<div>

    MOVA  { <Zd1>.B-<Zd4>.B }, ZA0<HV>.B[<Ws>, <offs1>:<offs4>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let nreg : integer{} = 4;
    let esize : integer{} = 8;
    let d : integer = UInt(Zd::‘00’);
    let n : integer = 0;
    let offset : integer = UInt(o2::‘00’);
    let vertical : boolean = V == ‘1’;

</div>

###### 16-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bf9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bf9" />

</div>

###### Encoding

<div>

    MOVA  { <Zd1>.H-<Zd4>.H }, <ZAn><HV>.H[<Ws>, <offs1>:<offs4>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let nreg : integer{} = 4;
    let esize : integer{} = 16;
    let d : integer = UInt(Zd::‘00’);
    let n : integer = UInt(ZAn);
    let offset : integer = UInt(o1::‘00’);
    let vertical : boolean = V == ‘1’;

</div>

###### 32-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a8a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a8a" />

</div>

###### Encoding

<div>

    MOVA  { <Zd1>.S-<Zd4>.S }, <ZAn><HV>.S[<Ws>, <offs1>:<offs4>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let nreg : integer{} = 4;
    let esize : integer{} = 32;
    let d : integer = UInt(Zd::‘00’);
    let n : integer = UInt(ZAn);
    let offset : integer = 0;
    let vertical : boolean = V == ‘1’;

</div>

###### 64-bit

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0fb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0fb" />

</div>

###### Encoding

<div>

    MOVA  { <Zd1>.D-<Zd4>.D }, <ZAn><HV>.D[<Ws>, <offs1>:<offs4>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedSVL() < 256 then
        EndOfDecode(Decode_UNDEF);
    end;
    let s : integer = UInt(‘011’::Rs);
    let nreg : integer{} = 4;
    let esize : integer{} = 64;
    let d : integer = UInt(Zd::‘00’);
    let n : integer = UInt(ZAn);
    let offset : integer = 0;
    let vertical : boolean = V == ‘1’;

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_mova_mz4_za_zd1__2">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<!-- -->

\<Zd4\>  
<a href="" id="isa_mova_mz4_za_zd4">​</a>

Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<!-- -->

\<HV\>  
<a href="" id="isa_mova_mz4_za_hv__3">​</a>

Is the horizontal or vertical slice indicator, encoded in “V”:

| **V** | **\<HV\>** |
|-------|------------|
| `0`   | `H`        |
| `1`   | `V`        |

<!-- -->

\<Ws\>  
<a href="" id="isa_mova_mz4_za_ws__3">​</a>

Is the 32-bit name of the slice index register W12-W15, encoded as “Rs” plus 12.

<!-- -->

\<offs1\>  
<a href="" id="isa_mova_mz4_za_offs1__9">​</a>

For the “8-bit” variant: is the first slice index offset, encoded as “o2” times 4.

<a href="" id="isa_mova_mz4_za_offs1__10">​</a>

For the “16-bit” variant: is the first slice index offset, encoded as “o1” times 4.

<a href="" id="isa_mova_mz4_za_offs1__6">​</a>

For the “32-bit” and “64-bit” variants: is the first slice index offset, with implicit value 0.

<!-- -->

\<offs4\>  
<a href="" id="isa_mova_mz4_za_offs4__3">​</a>

For the “8-bit” variant: is the fourth slice index offset, encoded as “o2” times 4 plus 3.

<a href="" id="isa_mova_mz4_za_offs4__5">​</a>

For the “16-bit” variant: is the fourth slice index offset, encoded as “o1” times 4 plus 3.

<a href="" id="isa_mova_mz4_za_offs4__4">​</a>

For the “32-bit” and “64-bit” variants: is the fourth slice index offset, with implicit value 3.

<!-- -->

\<ZAn\>  
<a href="" id="isa_mova_mz4_za_zan__0to1">​</a>

For the “16-bit” variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_mova_mz4_za_zan__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_mova_mz4_za_zan__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the “ZAn” field.

###### Alias Conditions

| **Alias**                              | **Is preferred when** |
|----------------------------------------|-----------------------|
| `MOV (tile to vector, four registers)` | `Unconditionally`     |

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    if nreg == 4 && esize == 64 && VL < 256 then EndOfDecode(Decode_UNDEF); end;
    let slices : integer = VL DIV esize;
    let index : bits(32) = X{32}(s);
    let slice : integer = ((UInt(index) - UInt(index) MOD nreg) + offset) MOD slices;
    for r = 0 to nreg-1 do
        let result : bits(VL) = ZAslice{VL}(n, esize, vertical, slice + r);
        Z{VL}(d + r) = result;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
