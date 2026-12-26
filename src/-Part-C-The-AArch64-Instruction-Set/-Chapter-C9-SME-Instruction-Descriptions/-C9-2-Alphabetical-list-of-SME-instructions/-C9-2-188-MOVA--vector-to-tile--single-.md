##### ​C9.2.188
MOVA (vector to tile, single)

##### C9.2.188 MOVA (vector to tile, single)

Move Z vector to ZA tile slice

This instruction operates on individual horizontal or vertical slices within a named ZA tile of the specified element size. The slice number within the tile is selected by the sum of the slice index register and immediate offset, modulo the number of such elements in a vector. The immediate offset is in the range 0 to the number of elements in a 128-bit vector segment minus 1.

Inactive elements in the destination slice remain unmodified.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-178-MOV--vector-to-tile--single-?lang=en#isa_mov_mova_za_p_rz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-178-MOV--vector-to-tile--single-?lang=en#isa_mov_mova_za_p_rz">MOV (vector to tile, single)</a>.

It has encodings from 5 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_8_bit">8-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_32_bit">32-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_64_bit">64-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_128_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-188-MOVA--vector-to-tile--single-?lang=en#isa_mova_za_p_rz_iclass_128_bit">128-bit</a>

###### 8-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b50?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b50" />

</div>

###### Encoding

<div>

    MOVA  ZA0<HV>.B[<Ws>, <offs>], <Pg>/M, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(Zn);
    let d : integer = 0;
    let offset : integer = UInt(o4);
    let esize : integer{} = 8;
    let vertical : boolean = V == ‘1’;

</div>

###### 16-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7de?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7de" />

</div>

###### Encoding

<div>

    MOVA  <ZAd><HV>.H[<Ws>, <offs>], <Pg>/M, <Zn>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(Zn);
    let d : integer = UInt(ZAd);
    let offset : integer = UInt(o3);
    let esize : integer{} = 16;
    let vertical : boolean = V == ‘1’;

</div>

###### 32-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad4c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad4c" />

</div>

###### Encoding

<div>

    MOVA  <ZAd><HV>.S[<Ws>, <offs>], <Pg>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(Zn);
    let d : integer = UInt(ZAd);
    let offset : integer = UInt(o2);
    let esize : integer{} = 32;
    let vertical : boolean = V == ‘1’;

</div>

###### 64-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b10?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b10" />

</div>

###### Encoding

<div>

    MOVA  <ZAd><HV>.D[<Ws>, <offs>], <Pg>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(Zn);
    let d : integer = UInt(ZAd);
    let offset : integer = UInt(o1);
    let esize : integer{} = 64;
    let vertical : boolean = V == ‘1’;

</div>

###### 128-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad29?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad29" />

</div>

###### Encoding

<div>

    MOVA  <ZAd><HV>.Q[<Ws>, <offs>], <Pg>/M, <Zn>.Q

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(Zn);
    let d : integer = UInt(ZAd);
    let offset : integer = 0;
    let esize : integer{} = 128;
    let vertical : boolean = V == ‘1’;

</div>

###### Assembler Symbols

\<HV\>  
<a href="" id="isa_mova_za_p_rz_hv__7">​</a>

Is the horizontal or vertical slice indicator, encoded in “V”:

| **V** | **\<HV\>** |
|-------|------------|
| `0`   | `H`        |
| `1`   | `V`        |

<!-- -->

\<Ws\>  
<a href="" id="isa_mova_za_p_rz_ws__3">​</a>

Is the 32-bit name of the slice index register W12-W15, encoded as “Rs” plus 12.

<!-- -->

\<offs\>  
<a href="" id="isa_mova_za_p_rz_offs__2">​</a>

For the “8-bit” variant: is the slice index offset, in the range 0 to 15, encoded in the “o4” field.

<a href="" id="isa_mova_za_p_rz_offs__4">​</a>

For the “16-bit” variant: is the slice index offset, in the range 0 to 7, encoded in the “o3” field.

<a href="" id="isa_mova_za_p_rz_offs__6">​</a>

For the “32-bit” variant: is the slice index offset, in the range 0 to 3, encoded in the “o2” field.

<a href="" id="isa_mova_za_p_rz_offs__3">​</a>

For the “64-bit” variant: is the slice index offset, in the range 0 to 1, encoded in the “o1” field.

<a href="" id="isa_mova_za_p_rz_offs__5">​</a>

For the “128-bit” variant: is the slice index offset, with implicit value 0.

<!-- -->

\<Pg\>  
<a href="" id="isa_mova_za_p_rz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_mova_za_p_rz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<ZAd\>  
<a href="" id="isa_mova_za_p_rz_zad__0to1">​</a>

For the “16-bit” variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mova_za_p_rz_zad__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mova_za_p_rz_zad__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the “ZAd” field.

<a href="" id="isa_mova_za_p_rz_zad__0tof">​</a>

For the “128-bit” variant: is the name of the ZA tile ZA0-ZA15 to be accessed, encoded in the “ZAd” field.

###### Alias Conditions

| **Alias**                      | **Is preferred when** |
|--------------------------------|-----------------------|
| `MOV (vector to tile, single)` | `Unconditionally`     |

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let dim : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = Z{VL}(n);
    let index : bits(32) = X{32}(s);
    let slice : integer = (UInt(index) + offset) MOD dim;
    var result : bits(VL) = ZAslice{VL}(d, esize, vertical, slice);
    for e = 0 to dim-1 do
        let element : bits(esize) = GetElem{esize, VL}(operand, e);
        if ActivePredicateElement{PL}(mask, e, esize) then
            result = SetElem{VL, esize}(result, e, element);
        end;
    end;
    ZAslice{VL}(d, esize, vertical, slice) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
