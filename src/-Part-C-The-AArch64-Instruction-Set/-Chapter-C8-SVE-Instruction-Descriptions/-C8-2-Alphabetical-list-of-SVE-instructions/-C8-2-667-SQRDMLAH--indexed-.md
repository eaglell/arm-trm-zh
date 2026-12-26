##### ​C8.2.667
SQRDMLAH (indexed)

##### C8.2.667 SQRDMLAH (indexed)

Signed saturating rounding doubling multiply-add high by indexed element

This instruction multiplies all signed elements within each 128-bit segment of the first source vector by the specified signed element of the corresponding second source vector segment, and then doubles the result and destructively adds the rounded high half of each result to the corresponding elements of the addend and destination vector. Each destination element is saturated to the N-bit element’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-667-SQRDMLAH--indexed-?lang=en#isa_sqrdmlah_z_zzzi_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-667-SQRDMLAH--indexed-?lang=en#isa_sqrdmlah_z_zzzi_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-667-SQRDMLAH--indexed-?lang=en#isa_sqrdmlah_z_zzzi_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-667-SQRDMLAH--indexed-?lang=en#isa_sqrdmlah_z_zzzi_iclass_32_bit">32-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-667-SQRDMLAH--indexed-?lang=en#isa_sqrdmlah_z_zzzi_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-667-SQRDMLAH--indexed-?lang=en#isa_sqrdmlah_z_zzzi_iclass_64_bit">64-bit</a>

###### 16-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d03?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d03" />

</div>

###### Encoding

<div>

    SQRDMLAH  <Zda>.H, <Zn>.H, <Zm>.H[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let index : integer{} = UInt(i3h::i3l);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### 32-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89884?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89884" />

</div>

###### Encoding

<div>

    SQRDMLAH  <Zda>.S, <Zn>.S, <Zm>.S[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let index : integer{} = UInt(i2);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### 64-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8983e?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8983e" />

</div>

###### Encoding

<div>

    SQRDMLAH  <Zda>.D, <Zn>.D, <Zm>.D[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let index : integer{} = UInt(i1);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_sqrdmlah_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_sqrdmlah_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sqrdmlah_z_zzzi_zm__4">​</a>

For the “16-bit” and “32-bit” variants: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_sqrdmlah_z_zzzi_zm__2">​</a>

For the “64-bit” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_sqrdmlah_z_zzzi_imm__78">​</a>

For the “16-bit” variant: is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_sqrdmlah_z_zzzi_imm__41">​</a>

For the “32-bit” variant: is the element index, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_sqrdmlah_z_zzzi_imm__42">​</a>

For the “64-bit” variant: is the element index, in the range 0 to 1, encoded in the “i1” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer{} = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let element1 : integer = SInt(GetElem{esize, VL}(operand1, e));
        let element2 : integer = SInt(GetElem{esize, VL}(operand2, s));
        let element3 : integer = SInt(GetElem{esize, VL}(operand3, e));
        let res : integer = element3 << esize + 2 * element1 * element2;
        result = SetElem{VL, esize}(result, e,
                                    SignedSat{esize}((res + 1 << (esize - 1)) >> esize));
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
