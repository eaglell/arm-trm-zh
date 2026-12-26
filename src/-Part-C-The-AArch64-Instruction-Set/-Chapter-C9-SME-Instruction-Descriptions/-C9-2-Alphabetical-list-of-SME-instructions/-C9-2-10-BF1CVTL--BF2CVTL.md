##### ​C9.2.10
BF1CVTL, BF2CVTL

##### C9.2.10 BF1CVTL, BF2CVTL

Multi-vector 8-bit floating-point convert to deinterleaved BFloat16

This instruction converts each 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the two-way deinterleaved results in the corresponding 16-bit elements of the destination vectors. BF1CVTL scales the values by 2<sup>-UInt(FPMR.LSCALE\[5:0\])</sup>. BF2CVTL scales the values by 2<sup>-UInt(FPMR.LSCALE2\[5:0\])</sup>. The 8-bit floating-point encoding format for BF1CVTL is selected by `FPMR.F8S1`. The 8-bit floating-point encoding format for BF2CVTL is selected by `FPMR.F8S2`.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-10-BF1CVTL--BF2CVTL?lang=en#isa_bf1cvtl_mz2_z8_iclass_bf1cvtl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-10-BF1CVTL--BF2CVTL?lang=en#isa_bf1cvtl_mz2_z8_iclass_bf1cvtl">BF1CVTL</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-10-BF1CVTL--BF2CVTL?lang=en#isa_bf1cvtl_mz2_z8_iclass_bf2cvtl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-10-BF1CVTL--BF2CVTL?lang=en#isa_bf1cvtl_mz2_z8_iclass_bf2cvtl">BF2CVTL</a>

###### BF1CVTL

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae28?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae28" />

</div>

###### Encoding

<div>

    BF1CVTL  { <Zd1>.H-<Zd2>.H }, <Zn>.B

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

###### BF2CVTL

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ff8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ff8" />

</div>

###### Encoding

<div>

    BF2CVTL  { <Zd1>.H-<Zd2>.H }, <Zn>.B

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
<a href="" id="isa_bf1cvtl_mz2_z8_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<Zd2\>  
<a href="" id="isa_bf1cvtl_mz2_z8_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_bf1cvtl_mz2_z8_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckFPMREnabled();
    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let pairs : integer{} = VL DIV 16;
    let operand : bits(VL) = Z{VL}(n);
    var result1 : bits(VL);
    var result2 : bits(VL);
    for p = 0 to pairs-1 do
        let element1 : bits(8) = GetElem{8, VL}(operand, 2*p + 0);
        let element2 : bits(8) = GetElem{8, VL}(operand, 2*p + 1);
        let res1 : bits(16) = FP8ConvertBF(element1, issrc2, FPCR(), FPMR());
        result1 = SetElem{VL, 16}(result1, p, res1);
        let res2 : bits(16) = FP8ConvertBF(element2, issrc2, FPCR(), FPMR());
        result2 = SetElem{VL, 16}(result2, p, res2);
    end;
    Z{VL}(d+0) = result1;
    Z{VL}(d+1) = result2;

</div>
