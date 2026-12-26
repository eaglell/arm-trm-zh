##### ​C8.2.677
SQRSHRUN

##### C8.2.677 SQRSHRUN

Signed saturating rounding shift right narrow by immediate to interleaved unsigned integer

This instruction shifts right by an immediate value the signed integer value in each element of the two source vectors, and places the two-way interleaved rounded results in the half-width destination elements. Each result element is saturated to the half-width N-bit element’s unsigned integer range 0 to (2<sup>N</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per destination element.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-677-SQRSHRUN?lang=en#isa_sqrshrun_z_mz2_iclass_8_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-677-SQRSHRUN?lang=en#isa_sqrshrun_z_mz2_iclass_8_bit">8-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-677-SQRSHRUN?lang=en#isa_sqrshrun_z_mz2_iclass_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-677-SQRSHRUN?lang=en#isa_sqrshrun_z_mz2_iclass_16_bit">16-bit</a>

###### 8-bit

###### (FEAT_SVE2p3 \|\| FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a188?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a188" />

</div>

###### Encoding

<div>

    SQRSHRUN  <Zd>.B, { <Zn1>.H-<Zn2>.H }, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);
    let shift : integer = esize - UInt(imm3);

</div>

###### 16-bit

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abed?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abed" />

</div>

###### Encoding

<div>

    SQRSHRUN  <Zd>.H, { <Zn1>.S-<Zn2>.S }, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);
    let shift : integer = esize - UInt(imm4);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqrshrun_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqrshrun_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_sqrshrun_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<const\>  
<a href="" id="isa_sqrshrun_z_mz2_const__12">​</a>

For the “8-bit” variant: is the immediate shift amount, in the range 1 to 8, encoded as 8 minus “imm3”.

<a href="" id="isa_sqrshrun_z_mz2_const__10">​</a>

For the “16-bit” variant: is the immediate shift amount, in the range 1 to 16, encoded as 16 minus “imm4”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    var result : bits(VL);
    for e = 0 to elements-1 do
        for i = 0 to 1 do
            let operand : bits(VL) = Z{VL}(n+i);
            let element : bits(2*esize) = GetElem{2*esize, VL}(operand, e);
            let res : integer = (SInt(element) + 1 << (shift-1)) >> shift;
            result = SetElem{VL, esize}(result, 2*e+i, UnsignedSat{esize}(res));
        end;
    end;
    Z{VL}(d) = result;

</div>
