##### ​C8.2.953 ZIP1,
ZIP2 (vectors)

##### C8.2.953 ZIP1, ZIP2 (vectors)

Interleave elements from two half vectors

This instruction interleaves alternating elements from the lowest or highest halves of the first and second source vectors, and places the values in the destination vector. This instruction is unpredicated.

The High halves (quadwords) and Low halves (quadwords) variants require an Effective SVE vector length of at least 256 bits. ID_AA64ZFR0_EL1.F64MM indicates whether the High halves (quadwords) and Low halves (quadwords) variants are implemented. The High halves (quadwords) and Low halves (quadwords) variants are illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_high_halves" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_high_halves">High halves</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_high_halves_quadwords" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_high_halves_quadwords">High halves (quadwords)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_low_halves" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_low_halves">Low halves</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_low_halves_quadwords" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-953-ZIP1--ZIP2--vectors-?lang=en#isa_zip1_z_zz_iclass_low_halves_quadwords">Low halves (quadwords)</a>

###### High halves

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adbf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adbf" />

</div>

###### Encoding

<div>

    ZIP2  <Zd>.<T>, <Zn>.<T>, <Zm>.<T>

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

###### High halves (quadwords)

###### (FEAT_F64MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0bd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0bd" />

</div>

###### Encoding

<div>

    ZIP2  <Zd>.Q, <Zn>.Q, <Zm>.Q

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

###### Low halves

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8991e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8991e" />

</div>

###### Encoding

<div>

    ZIP1  <Zd>.<T>, <Zn>.<T>, <Zm>.<T>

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

###### Low halves (quadwords)

###### (FEAT_F64MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af76?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af76" />

</div>

###### Encoding

<div>

    ZIP1  <Zd>.Q, <Zn>.Q, <Zm>.Q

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

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_zip1_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_zip1_z_zz_t__5">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zn\>  
<a href="" id="isa_zip1_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_zip1_z_zz_zm">​</a>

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
    let base : integer{} = part * pairs;
    for p = 0 to pairs - 1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, base+p);
        result = SetElem{VL, esize}(result, 2*p+0, op1elt);
        let op2elt : bits(esize) = GetElem{esize, VL}(operand2, base+p);
        result = SetElem{VL, esize}(result, 2*p+1, op2elt);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
