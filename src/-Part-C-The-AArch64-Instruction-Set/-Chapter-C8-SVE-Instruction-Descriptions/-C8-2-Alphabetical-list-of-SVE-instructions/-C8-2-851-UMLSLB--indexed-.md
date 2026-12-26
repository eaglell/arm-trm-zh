##### ​C8.2.851
UMLSLB (indexed)

##### C8.2.851 UMLSLB (indexed)

Unsigned multiply-subtract long by indexed element (bottom)

This instruction multiplies the even-numbered unsigned elements within each 128-bit segment of the first source vector by the specified unsigned element in the corresponding second source vector segment, and destructively subtracts the results from the overlapping double-width elements of the addend vector.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-851-UMLSLB--indexed-?lang=en#isa_umlslb_z_zzzi_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-851-UMLSLB--indexed-?lang=en#isa_umlslb_z_zzzi_iclass_32_bit">32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-851-UMLSLB--indexed-?lang=en#isa_umlslb_z_zzzi_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-851-UMLSLB--indexed-?lang=en#isa_umlslb_z_zzzi_iclass_64_bit">64-bit</a>

###### 32-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a23e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a23e" />

</div>

###### Encoding

<div>

    UMLSLB  <Zda>.S, <Zn>.H, <Zm>.H[<imm>]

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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad76?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad76" />

</div>

###### Encoding

<div>

    UMLSLB  <Zda>.D, <Zn>.S, <Zm>.S[<imm>]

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
<a href="" id="isa_umlslb_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_umlslb_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_umlslb_z_zzzi_zm__4">​</a>

For the “32-bit” variant: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_umlslb_z_zzzi_zm__2">​</a>

For the “64-bit” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_umlslb_z_zzzi_imm__78">​</a>

For the “32-bit” variant: is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_umlslb_z_zzzi_imm__88">​</a>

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
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, 2 * e + sel);
        let element1 : integer = UInt(op1elt);
        let op2elt : bits(esize) = GetElem{esize, VL}(operand2, 2 * s + index);
        let element2 : integer = UInt(op2elt);
        let product : bits(2*esize) = (element1 * element2)[2*esize-1:0];
        let res : bits(2*esize) = GetElem{2*esize, VL}(result, e);
        result = SetElem{VL, 2*esize}(result, e, res - product);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
