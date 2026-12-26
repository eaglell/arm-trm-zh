##### ​C8.2.518
PMULLB

##### C8.2.518 PMULLB

Polynomial multiply long (bottom)

This instruction performs a polynomial multiplication over \[0, 1\] of the even-numbered elements of the first source vector by the corresponding elements of the second source vector, and places the results in the overlapping double-width elements of the destination vector. This instruction is unpredicated.

ID_AA64ZFR0_EL1.AES indicates whether the 128-bit element variant is implemented. The 128-bit element variant is legal when executed in Streaming SVE mode if one of the following is true:

- Both FEAT_SSVE_AES and FEAT_SVE_PMULL128 are implemented.
- FEAT_SME_FA64 is implemented and enabled.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-518-PMULLB?lang=en#isa_pmullb_z_zz_iclass_16_bit_or_64_bit_elements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-518-PMULLB?lang=en#isa_pmullb_z_zz_iclass_16_bit_or_64_bit_elements">16-bit or 64-bit elements</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-518-PMULLB?lang=en#isa_pmullb_z_zz_iclass_128_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-518-PMULLB?lang=en#isa_pmullb_z_zz_iclass_128_bit_element">128-bit element</a>

###### 16-bit or 64-bit elements

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b227?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b227" />

</div>

###### Encoding

<div>

    PMULLB  <Zd>.<T>, <Zn>.<Tb>, <Zm>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);

</div>

###### 128-bit element

###### (FEAT_SVE_PMULL128)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89db7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89db7" />

</div>

###### Encoding

<div>

    PMULLB  <Zd>.Q, <Zn>.D, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_PMULL128) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 128;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_pmullb_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_pmullb_z_zz_t__68">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `01`     | `H`        |
| `10`     | `RESERVED` |
| `11`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_pmullb_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_pmullb_z_zz_tb__6">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `01`     | `B`        |
| `10`     | `RESERVED` |
| `11`     | `S`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_pmullb_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    if esize == 128 then
        if IsFeatureImplemented(FEAT_SSVE_AES) then
            CheckSVEEnabled();
        else
            CheckNonStreamingSVEEnabled();
        end;
    else
        CheckSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        var product : bits(esize);
        let element1 : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand1, 2*e + 0);
        let element2 : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand2, 2*e + 0);
        product = PolynomialMult{esize DIV 2, esize DIV 2}(element1, element2);
        result = SetElem{VL, esize}(result, e, product);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
