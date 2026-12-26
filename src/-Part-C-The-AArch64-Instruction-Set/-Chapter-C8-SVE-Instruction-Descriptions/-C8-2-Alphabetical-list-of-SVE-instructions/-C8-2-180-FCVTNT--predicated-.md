##### ​C8.2.180
FCVTNT (predicated)

##### C8.2.180 FCVTNT (predicated)

Floating-point narrowing convert (top, predicated)

This instruction converts Active floating-point elements from the source vector to the next lower precision, and places the results in the odd-numbered half-width elements of the destination vector, leaving the even-numbered elements unchanged. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_single_precision_to_half_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_single_precision_to_half_precision_merging">Single-precision to half-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_single_precision_to_half_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_single_precision_to_half_precision_zeroing">Single-precision to half-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_double_precision_to_single_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_double_precision_to_single_precision_merging">Double-precision to single-precision, merging</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_double_precision_to_single_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-180-FCVTNT--predicated-?lang=en#isa_fcvtnt_z_p_z_iclass_double_precision_to_single_precision_zeroing">Double-precision to single-precision, zeroing</a>

###### Single-precision to half-precision, merging

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a576?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a576" />

</div>

###### Encoding

<div>

    FCVTNT  <Zd>.H, <Pg>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let merging : boolean = TRUE;

</div>

###### Single-precision to half-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a00d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a00d" />

</div>

###### Encoding

<div>

    FCVTNT  <Zd>.H, <Pg>/Z, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let merging : boolean = FALSE;

</div>

###### Double-precision to single-precision, merging

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acdb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acdb" />

</div>

###### Encoding

<div>

    FCVTNT  <Zd>.S, <Pg>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let merging : boolean = TRUE;

</div>

###### Double-precision to single-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899b6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899b6" />

</div>

###### Encoding

<div>

    FCVTNT  <Zd>.S, <Pg>/Z, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvtnt_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_fcvtnt_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcvtnt_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let halfesize : integer{} = esize DIV 2;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(VL) = Z{VL}(d);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand, e);
            let res : bits(halfesize) = FPConvertSVE{halfesize, esize}(element, FPCR());
            result = SetElem{VL, halfesize}(result, 2*e + 1, res);
        elsif !merging then
            result = SetElem{VL, halfesize}(result, 2*e + 1, Zeros{halfesize}());
        end;
    end;
    Z{VL}(d) = result;

</div>
