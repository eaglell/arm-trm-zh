##### ​C9.2.57
F1CVT, F2CVT

##### C9.2.57 F1CVT, F2CVT

Multi-vector 8-bit floating-point convert to half-precision

This instruction converts each 8-bit floating-point element of the source vector to half-precision while downscaling the value, and places the results in the corresponding 16-bit elements of the destination vectors. F1CVT scales the values by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup>. F2CVT scales the values by 2<sup>-UInt(FPMR.LSCALE2\[3:0\])</sup>. The 8-bit floating-point encoding format for F1CVT is selected by `FPMR.F8S1`. The 8-bit floating-point encoding format for F2CVT is selected by `FPMR.F8S2`.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-57-F1CVT--F2CVT?lang=en#isa_f1cvt_mz2_z8_iclass_f1cvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-57-F1CVT--F2CVT?lang=en#isa_f1cvt_mz2_z8_iclass_f1cvt">F1CVT</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-57-F1CVT--F2CVT?lang=en#isa_f1cvt_mz2_z8_iclass_f2cvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-57-F1CVT--F2CVT?lang=en#isa_f1cvt_mz2_z8_iclass_f2cvt">F2CVT</a>

###### F1CVT

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac85?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac85" />

</div>

###### Encoding

<div>

    F1CVT  { <Zd1>.H-<Zd2>.H }, <Zn>.B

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

###### F2CVT

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e83?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e83" />

</div>

###### Encoding

<div>

    F2CVT  { <Zd1>.H-<Zd2>.H }, <Zn>.B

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
<a href="" id="isa_f1cvt_mz2_z8_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<Zd2\>  
<a href="" id="isa_f1cvt_mz2_z8_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_f1cvt_mz2_z8_zn">​</a>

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
        let converted : bits(16) = FP8ConvertFP(element, issrc2, FPCR(), FPMR());
        result = SetElem{2*VL, 16}(result, e, converted);
    end;
    Z{VL}(d+0) = result[VL-1:0];
    Z{VL}(d+1) = result[2*VL-1:VL];

</div>
