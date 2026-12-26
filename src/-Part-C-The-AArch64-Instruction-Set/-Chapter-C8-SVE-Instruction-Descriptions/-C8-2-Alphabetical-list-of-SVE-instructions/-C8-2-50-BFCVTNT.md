##### ​C8.2.50
BFCVTNT

##### C8.2.50 BFCVTNT

Single-precision convert to BFloat16 (top, predicated)

This instruction converts each Active floating-point element of the source vector from single-precision to BFloat16 floating-point, and places the results in the odd-numbered 16-bit elements of the destination vector, leaving the even-numbered elements unchanged. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

ID_AA64ZFR0_EL1.BF16 indicates whether this instruction is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-50-BFCVTNT?lang=en#isa_bfcvtnt_z_p_z_iclass_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-50-BFCVTNT?lang=en#isa_bfcvtnt_z_p_z_iclass_merging">Merging</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-50-BFCVTNT?lang=en#isa_bfcvtnt_z_p_z_iclass_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-50-BFCVTNT?lang=en#isa_bfcvtnt_z_p_z_iclass_zeroing">Zeroing</a>

###### Merging

###### ((FEAT_SVE \|\| FEAT_SME) && FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b235?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b235" />

</div>

###### Encoding

<div>

    BFCVTNT  <Zd>.H, <Pg>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME)) ||
        !IsFeatureImplemented(FEAT_BF16)) then EndOfDecode(Decode_UNDEF); end;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let merging : boolean = TRUE;

</div>

###### Zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a03d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a03d" />

</div>

###### Encoding

<div>

    BFCVTNT  <Zd>.H, <Pg>/Z, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_bfcvtnt_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_bfcvtnt_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfcvtnt_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV 32;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, 32) then Z{VL}(n) else Zeros{VL};
    var result : bits(VL) = Z{VL}(d);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, 32) then
            let elem : bits(32) = GetElem{32, VL}(operand, e);
            result = SetElem{VL, 16}(result, 2*e+1, FPConvertBF(elem, FPCR()));
        elsif !merging then
            result = SetElem{VL, 16}(result, 2*e+1, Zeros{16});
        end;
    end;
    Z{VL}(d) = result;

</div>
