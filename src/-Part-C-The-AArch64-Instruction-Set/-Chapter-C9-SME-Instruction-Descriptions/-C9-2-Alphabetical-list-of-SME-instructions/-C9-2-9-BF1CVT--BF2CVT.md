##### ​C9.2.9
BF1CVT, BF2CVT

##### C9.2.9 BF1CVT, BF2CVT

Multi-vector 8-bit floating-point convert to BFloat16

This instruction converts each 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the results in the corresponding 16-bit elements of the destination vectors. BF1CVT scales the values by 2<sup>-UInt(FPMR.LSCALE\[5:0\])</sup>. BF2CVT scales the values by 2<sup>-UInt(FPMR.LSCALE2\[5:0\])</sup>. The 8-bit floating-point encoding format for BF1CVT is selected by `FPMR.F8S1`. The 8-bit floating-point encoding format for BF2CVT is selected by `FPMR.F8S2`.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-9-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_mz2_z8_iclass_bf1cvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-9-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_mz2_z8_iclass_bf1cvt">BF1CVT</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-9-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_mz2_z8_iclass_bf2cvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-9-BF1CVT--BF2CVT?lang=en#isa_bf1cvt_mz2_z8_iclass_bf2cvt">BF2CVT</a>

###### BF1CVT

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9ee?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9ee" />

</div>

###### Encoding

<div>

    BF1CVT  { <Zd1>.H-<Zd2>.H }, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd::‘0’);
    let issrc2 : boolean = FALSE;

</div>

###### BF2CVT

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1b2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1b2" />

</div>

###### Encoding

<div>

    BF2CVT  { <Zd1>.H-<Zd2>.H }, <Zn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd::‘0’);
    let issrc2 : boolean = TRUE;

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_bf1cvt_mz2_z8_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<Zd2\>  
<a href="" id="isa_bf1cvt_mz2_z8_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_bf1cvt_mz2_z8_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckFPMREnabled();
    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 8;
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(2*VL);
    for e = 0 to elements-1 do
        let element : bits(8) = GetElem{8, VL}(operand, e);
        let converted : bits(16) = FP8ConvertBF(element, issrc2, FPCR(), FPMR());
        result = SetElem{2*VL, 16}(result, e, converted);
    end;
    Z{VL}(d+0) = result[VL-1:0];
    Z{VL}(d+1) = result[2*VL-1:VL];

</div>
