##### ​C8.2.809 TRN1,
TRN2 (vectors)

##### C8.2.809 TRN1, TRN2 (vectors)

Interleave even or odd elements from two vectors

This instruction interleaves alternating even-numbered or odd-numbered elements from the first and second source vectors, and places the values in the destination vector. This instruction is unpredicated.

The Even (quadwords) and Odd (quadwords) variants require an Effective SVE vector length of at least 256 bits. ID_AA64ZFR0_EL1.F64MM indicates whether the Even (quadwords) and Odd (quadwords) variants are implemented. The Even (quadwords) and Odd (quadwords) variants are illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_even" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_even">Even</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_even_quadwords" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_even_quadwords">Even (quadwords)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_odd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_odd">Odd</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_odd_quadwords" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-809-TRN1--TRN2--vectors-?lang=en#isa_trn1_z_zz_iclass_odd_quadwords">Odd (quadwords)</a>

###### Even

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89aac?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89aac" />

</div>

###### Encoding

<div>

    TRN1  <Zd>.<T>, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);
    let part : integer{} = 0;

</div>

###### Even (quadwords)

###### (FEAT_F64MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a11f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a11f" />

</div>

###### Encoding

<div>

    TRN1  <Zd>.Q, <Zn>.Q, <Zm>.Q

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F64MM) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedVL() < 256 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 128;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);
    let part : integer{} = 0;

</div>

###### Odd

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a522?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a522" />

</div>

###### Encoding

<div>

    TRN2  <Zd>.<T>, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);
    let part : integer{} = 1;

</div>

###### Odd (quadwords)

###### (FEAT_F64MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b325?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b325" />

</div>

###### Encoding

<div>

    TRN2  <Zd>.Q, <Zn>.Q, <Zm>.Q

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F64MM) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedVL() < 256 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 128;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);
    let part : integer{} = 1;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_trn1_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_trn1_z_zz_t__5">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zn\>  
<a href="" id="isa_trn1_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_trn1_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    if esize < 128 then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    if VL < esize * 2 then EndOfDecode(Decode_UNDEF); end;
    let pairs : integer{} = VL DIV (esize * 2);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Zeros{VL};
    for p = 0 to pairs - 1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, 2*p+part);
        result = SetElem{VL, esize}(result, 2*p+0, op1elt);
        let op2elt : bits(esize) = GetElem{esize, VL}(operand2, 2*p+part);
        result = SetElem{VL, esize}(result, 2*p+1, op2elt);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
