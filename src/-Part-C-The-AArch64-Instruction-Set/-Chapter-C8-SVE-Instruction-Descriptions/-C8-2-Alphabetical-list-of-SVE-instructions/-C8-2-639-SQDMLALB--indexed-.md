##### ​C8.2.639
SQDMLALB (indexed)

##### C8.2.639 SQDMLALB (indexed)

Signed saturating doubling multiply-add by indexed element (bottom)

This instruction multiples the even-numbered signed elements within each 128-bit segment of the first source vector by the specified signed element in the corresponding second source vector segment and then doubles the result of the multiplication. Each intermediate value is saturated to the double-width N-bit value’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1 and is then destructively added to the overlapping double-width elements of the addend and destination vector. Each destination element is saturated to the double-width N-bit element’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-639-SQDMLALB--indexed-?lang=en#isa_sqdmlalb_z_zzzi_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-639-SQDMLALB--indexed-?lang=en#isa_sqdmlalb_z_zzzi_iclass_32_bit">32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-639-SQDMLALB--indexed-?lang=en#isa_sqdmlalb_z_zzzi_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-639-SQDMLALB--indexed-?lang=en#isa_sqdmlalb_z_zzzi_iclass_64_bit">64-bit</a>

###### 32-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8cb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8cb" />

</div>

###### Encoding

<div>

    SQDMLALB  <Zda>.S, <Zn>.H, <Zm>.H[<imm>]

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
    let sel : integer{} = 0;

</div>

###### 64-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab04?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab04" />

</div>

###### Encoding

<div>

    SQDMLALB  <Zda>.D, <Zn>.S, <Zm>.S[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let index : integer{} = UInt(i2h::i2l);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sel : integer{} = 0;

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_sqdmlalb_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_sqdmlalb_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sqdmlalb_z_zzzi_zm__4">​</a>

For the “32-bit” variant: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_sqdmlalb_z_zzzi_zm__2">​</a>

For the “64-bit” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_sqdmlalb_z_zzzi_imm__78">​</a>

For the “32-bit” variant: is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_sqdmlalb_z_zzzi_imm__88">​</a>

For the “64-bit” variant: is the element index, in the range 0 to 3, encoded in the “i2h:i2l” fields.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    let eltspersegment : integer{} = 128 DIV (2 * esize);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Z{VL}(da);
    for e = 0 to elements-1 do
        let s : integer{} = e - e MOD eltspersegment;
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, 2 * e + sel);
        let element2 : bits(esize) = GetElem{esize, VL}(operand2, 2 * s + index);
        let element3 : bits(2*esize) = GetElem{2*esize, VL}(result, e);
        let product : integer = SInt(SignedSat{2*esize}(2 * SInt(element1) * SInt(element2)));
        let res : integer = SInt(element3) + product;
        result = SetElem{VL, 2*esize}(result, e, SignedSat{2*esize}(res));
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
