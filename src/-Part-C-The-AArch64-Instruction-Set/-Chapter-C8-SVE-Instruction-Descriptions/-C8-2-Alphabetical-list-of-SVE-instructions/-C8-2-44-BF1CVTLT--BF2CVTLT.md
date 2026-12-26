##### ​C8.2.44
BF1CVTLT, BF2CVTLT

##### C8.2.44 BF1CVTLT, BF2CVTLT

8-bit floating-point convert to BFloat16 (top)

This instruction converts each odd-numbered 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the results in the overlapping 16-bit elements of the destination vector. BF1CVTLT scales the values by 2<sup>-UInt(FPMR.LSCALE\[5:0\])</sup>. BF2CVTLT scales the values by 2<sup>-UInt(FPMR.LSCALE2\[5:0\])</sup>.

The 8-bit floating-point encoding format for BF1CVTLT is selected by `FPMR.F8S1`. The 8-bit floating-point encoding format for BF2CVTLT is selected by `FPMR.F8S2`.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-44-BF1CVTLT--BF2CVTLT?lang=en#isa_bf1cvtlt_z_z8_iclass_bf1cvtlt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-44-BF1CVTLT--BF2CVTLT?lang=en#isa_bf1cvtlt_z_z8_iclass_bf1cvtlt">BF1CVTLT</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-44-BF1CVTLT--BF2CVTLT?lang=en#isa_bf1cvtlt_z_z8_iclass_bf2cvtlt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-44-BF1CVTLT--BF2CVTLT?lang=en#isa_bf1cvtlt_z_z8_iclass_bf2cvtlt">BF2CVTLT</a>

###### BF1CVTLT

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a13e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a13e" />

</div>

###### Encoding

<div>

    BF1CVTLT  <Zd>.H, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_FP8)) then EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let issrc2 : boolean = FALSE;

</div>

###### BF2CVTLT

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7f4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7f4" />

</div>

###### Encoding

<div>

    BF2CVTLT  <Zd>.H, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_FP8)) then EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let issrc2 : boolean = TRUE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_bf1cvtlt_z_z8_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bf1cvtlt_z_z8_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckFPMREnabled();
    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand, 2*e + 1);
        let res : bits(esize) = FP8ConvertBF(element, issrc2, FPCR(), FPMR());
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>
