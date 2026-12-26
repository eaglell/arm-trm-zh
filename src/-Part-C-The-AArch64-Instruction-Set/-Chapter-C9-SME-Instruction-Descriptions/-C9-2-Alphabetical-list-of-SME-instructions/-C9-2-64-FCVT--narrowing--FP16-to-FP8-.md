##### ​C9.2.64 FCVT
(narrowing, FP16 to FP8)

##### C9.2.64 FCVT (narrowing, FP16 to FP8)

Multi-vector half-precision convert to 8-bit floating-point

This instruction converts each half-precision element of the two source vectors to 8-bit floating-point while scaling the value by 2<sup>SInt(FPMR.NSCALE\[4:0\])</sup>, and places the results in the half-width elements of the destination vector. The 8-bit floating-point encoding format is selected by `FPMR.F8D`.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae83?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae83" />

</div>

###### Encoding

<div>

    FCVT  <Zd>.B, { <Zn1>.H-<Zn2>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvt_z8_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fcvt_z8_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fcvt_z8_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

###### Operation

<div>

    CheckFPMREnabled();
    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 16;
    var result : bits(VL);
    let operand1 : bits(VL) = Z{VL}(n+0);
    let operand2 : bits(VL) = Z{VL}(n+1);
    for e = 0 to elements-1 do
        let element1 : bits(16) = GetElem{16, VL}(operand1, e);
        let element2 : bits(16) = GetElem{16, VL}(operand2, e);
        let res1 : bits(8) = FPConvertFP8{8, 16}(element1, FPCR(), FPMR());
        result = SetElem{VL, 8}(result, 0*elements + e, res1);
        let res2 : bits(8) = FPConvertFP8{8, 16}(element2, FPCR(), FPMR());
        result = SetElem{VL, 8}(result, 1*elements + e, res2);
    end;
    Z{VL}(d) = result;

</div>
