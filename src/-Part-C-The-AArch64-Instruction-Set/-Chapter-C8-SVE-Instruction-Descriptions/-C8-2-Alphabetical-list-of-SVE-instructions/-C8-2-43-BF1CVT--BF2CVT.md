##### ​C8.2.43
BF1CVT, BF2CVT

##### C8.2.43 BF1CVT, BF2CVT

8-bit floating-point convert to BFloat16

This instruction converts each even-numbered 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the results in the overlapping 16-bit elements of the destination vector. BF1CVT scales the values by 2<sup>-UInt(FPMR.LSCALE\[5:0\])</sup>. BF2CVT scales the values by 2<sup>-UInt(FPMR.LSCALE2\[5:0\])</sup>.

The 8-bit floating-point encoding format for BF1CVT is selected by `FPMR.F8S1`. The 8-bit floating-point encoding format for BF2CVT is selected by `FPMR.F8S2`.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-43-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_z_z8_iclass_bf1cvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-43-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_z_z8_iclass_bf1cvt">BF1CVT</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-43-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_z_z8_iclass_bf2cvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-43-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_z_z8_iclass_bf2cvt">BF2CVT</a>

###### BF1CVT

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8982b?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8982b" />

</div>

###### Encoding

<div>

    BF1CVT  <Zd>.H, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_FP8)) then EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 8;
    let d_esize : integer{} = 16;
    let issrc2 : boolean = FALSE;

</div>

###### BF2CVT

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aed7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aed7" />

</div>

###### Encoding

<div>

    BF2CVT  <Zd>.H, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_FP8)) then EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 8;
    let d_esize : integer{} = 16;
    let issrc2 : boolean = TRUE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_bf1cvt_z_z8_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bf1cvt_z_z8_zn">​</a>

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
        let element : bits(esize) = GetElem{esize, VL}(operand, e);
        var res : bits(d_esize) = FP8ConvertBF(element[s_esize-1:0], issrc2, FPCR(), FPMR());
        res = ZeroExtend{esize}(res);
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>
