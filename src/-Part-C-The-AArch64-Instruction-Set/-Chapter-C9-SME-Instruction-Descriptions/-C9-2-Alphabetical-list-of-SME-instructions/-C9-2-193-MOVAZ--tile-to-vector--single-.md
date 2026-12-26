##### ​C9.2.193
MOVAZ (tile to vector, single)

##### C9.2.193 MOVAZ (tile to vector, single)

Move and zero ZA tile slice to Z vector

This instruction operates on a horizontal or vertical slice within a named ZA tile of the specified element size. The tile slice is zeroed after moving its contents to the destination vector.

The slice number within the tile is selected by the sum of the slice index register and immediate offset, modulo the number of such elements in a vector. The immediate offset is in the range 0 to the number of elements in a 128-bit vector segment minus 1.

This instruction is unpredicated.

It has encodings from 5 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_8_bit">8-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_32_bit">32-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_64_bit">64-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_128_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-193-MOVAZ--tile-to-vector--single-?lang=en#isa_movaz_z_rza_iclass_128_bit">128-bit</a>

###### 8-bit

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a98b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a98b" />

</div>

###### Encoding

<div>

    MOVAZ  <Zd>.B, ZA0<HV>.B[<Ws>, <offs>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let n : integer = 0;
    let offset : integer = UInt(o4);
    let esize : integer{} = 8;
    let d : integer = UInt(Zd);
    let vertical : boolean = V == ‘1’;

</div>

###### 16-bit

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89938?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89938" />

</div>

###### Encoding

<div>

    MOVAZ  <Zd>.H, <ZAn><HV>.H[<Ws>, <offs>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(ZAn);
    let offset : integer = UInt(o3);
    let esize : integer{} = 16;
    let d : integer = UInt(Zd);
    let vertical : boolean = V == ‘1’;

</div>

###### 32-bit

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af46?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af46" />

</div>

###### Encoding

<div>

    MOVAZ  <Zd>.S, <ZAn><HV>.S[<Ws>, <offs>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(ZAn);
    let offset : integer = UInt(o2);
    let esize : integer{} = 32;
    let d : integer = UInt(Zd);
    let vertical : boolean = V == ‘1’;

</div>

###### 64-bit

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2d1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2d1" />

</div>

###### Encoding

<div>

    MOVAZ  <Zd>.D, <ZAn><HV>.D[<Ws>, <offs>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(ZAn);
    let offset : integer = UInt(o1);
    let esize : integer{} = 64;
    let d : integer = UInt(Zd);
    let vertical : boolean = V == ‘1’;

</div>

###### 128-bit

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cf6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cf6" />

</div>

###### Encoding

<div>

    MOVAZ  <Zd>.Q, <ZAn><HV>.Q[<Ws>, <offs>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let s : integer = UInt(‘011’::Rs);
    let n : integer = UInt(ZAn);
    let offset : integer = 0;
    let esize : integer{} = 128;
    let d : integer = UInt(Zd);
    let vertical : boolean = V == ‘1’;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_movaz_z_rza_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<HV\>  
<a href="" id="isa_movaz_z_rza_hv__4">​</a>

Is the horizontal or vertical slice indicator, encoded in “V”:

| **V** | **\<HV\>** |
|-------|------------|
| `0`   | `H`        |
| `1`   | `V`        |

<!-- -->

\<Ws\>  
<a href="" id="isa_movaz_z_rza_ws__3">​</a>

Is the 32-bit name of the slice index register W12-W15, encoded as “Rs” plus 12.

<!-- -->

\<offs\>  
<a href="" id="isa_movaz_z_rza_offs__2">​</a>

For the “8-bit” variant: is the slice index offset, in the range 0 to 15, encoded in the “o4” field.

<a href="" id="isa_movaz_z_rza_offs__4">​</a>

For the “16-bit” variant: is the slice index offset, in the range 0 to 7, encoded in the “o3” field.

<a href="" id="isa_movaz_z_rza_offs__6">​</a>

For the “32-bit” variant: is the slice index offset, in the range 0 to 3, encoded in the “o2” field.

<a href="" id="isa_movaz_z_rza_offs__3">​</a>

For the “64-bit” variant: is the slice index offset, in the range 0 to 1, encoded in the “o1” field.

<a href="" id="isa_movaz_z_rza_offs__5">​</a>

For the “128-bit” variant: is the slice index offset, with implicit value 0.

<!-- -->

\<ZAn\>  
<a href="" id="isa_movaz_z_rza_zan__0to1">​</a>

For the “16-bit” variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_movaz_z_rza_zan__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_movaz_z_rza_zan__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the “ZAn” field.

<a href="" id="isa_movaz_z_rza_zan__0tof">​</a>

For the “128-bit” variant: is the name of the ZA tile ZA0-ZA15 to be accessed, encoded in the “ZAn” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let dim : integer = VL DIV esize;
    let index : bits(32) = X{32}(s);
    let slice : integer = (UInt(index) + offset) MOD dim;
    let operand : bits(VL) = ZAslice{VL}(n, esize, vertical, slice);
    ZAslice{VL}(n, esize, vertical, slice) = Zeros{VL};
    Z{VL}(d) = operand;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
