##### ​C8.2.671
SQRDMULH (indexed)

##### C8.2.671 SQRDMULH (indexed)

Signed saturating rounding doubling multiply high by indexed element

This instruction multiplies all signed elements within each 128-bit segment of the first source vector by the specified signed element in the corresponding second source vector segment, then doubles and places the most significant rounded half of the result in the corresponding elements of the destination vector register. Each result element is saturated to the N-bit element’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-671-SQRDMULH--indexed-?lang=en#isa_sqrdmulh_z_zzi_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-671-SQRDMULH--indexed-?lang=en#isa_sqrdmulh_z_zzi_iclass_16_bit">16-bit</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-671-SQRDMULH--indexed-?lang=en#isa_sqrdmulh_z_zzi_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-671-SQRDMULH--indexed-?lang=en#isa_sqrdmulh_z_zzi_iclass_32_bit">32-bit</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-671-SQRDMULH--indexed-?lang=en#isa_sqrdmulh_z_zzi_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-671-SQRDMULH--indexed-?lang=en#isa_sqrdmulh_z_zzi_iclass_64_bit">64-bit</a>

###### 16-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a35a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a35a" />

</div>

###### Encoding

<div>

    SQRDMULH  <Zd>.H, <Zn>.H, <Zm>.H[<imm>]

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
    let d : integer = UInt(Zd);

</div>

###### 32-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a348?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a348" />

</div>

###### Encoding

<div>

    SQRDMULH  <Zd>.S, <Zn>.S, <Zm>.S[<imm>]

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
    let d : integer = UInt(Zd);

</div>

###### 64-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a475?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a475" />

</div>

###### Encoding

<div>

    SQRDMULH  <Zd>.D, <Zn>.D, <Zm>.D[<imm>]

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
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqrdmulh_z_zzi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_sqrdmulh_z_zzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sqrdmulh_z_zzi_zm__4">​</a>

For the “16-bit” and “32-bit” variants: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_sqrdmulh_z_zzi_zm__2">​</a>

For the “64-bit” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_sqrdmulh_z_zzi_imm__78">​</a>

For the “16-bit” variant: is the element index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_sqrdmulh_z_zzi_imm__41">​</a>

For the “32-bit” variant: is the element index, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_sqrdmulh_z_zzi_imm__42">​</a>

For the “64-bit” variant: is the element index, in the range 0 to 1, encoded in the “i1” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer{} = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer{} = e - e MOD eltspersegment;
        let s : integer{} = segmentbase + index;
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element1 : integer = SInt(op1elt);
        let op2elt : bits(esize) = GetElem{esize, VL}(operand2, s);
        let element2 : integer = SInt(op2elt);
        let res : integer = 2 * element1 * element2;
        result = SetElem{VL, esize}(result, e,
                                    SignedSat{esize}((res + 1 << (esize - 1)) >> esize));
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
