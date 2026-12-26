##### ​C9.2.65 FCVT
(narrowing, FP32 to FP8)

##### C9.2.65 FCVT (narrowing, FP32 to FP8)

Multi-vector single-precision convert to 8-bit floating-point

This instruction converts each single-precision element of the four source vectors to 8-bit floating-point while scaling the value by 2<sup>SInt(FPMR.NSCALE)</sup>, and places the results in the quarter-width elements of the destination vector. The 8-bit floating-point encoding format is selected by `FPMR.F8D`.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a574?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a574" />

</div>

###### Encoding

<div>

    FCVT  <Zd>.B, { <Zn1>.S-<Zn4>.S }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn::‘00’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvt_z8_mz4_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fcvt_z8_mz4_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn4\>  
<a href="" id="isa_fcvt_z8_mz4_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckFPMREnabled();
    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 32;
    var result : bits(VL);
    let operand1 : bits(VL) = Z{VL}(n+0);
    let operand2 : bits(VL) = Z{VL}(n+1);
    let operand3 : bits(VL) = Z{VL}(n+2);
    let operand4 : bits(VL) = Z{VL}(n+3);
    for e = 0 to elements-1 do
        let element1 : bits(32) = GetElem{32, VL}(operand1, e);
        let element2 : bits(32) = GetElem{32, VL}(operand2, e);
        let element3 : bits(32) = GetElem{32, VL}(operand3, e);
        let element4 : bits(32) = GetElem{32, VL}(operand4, e);
        let res1 : bits(8) = FPConvertFP8{8, 32}(element1, FPCR(), FPMR());
        result = SetElem{VL, 8}(result, 0*elements + e, res1);
        let res2 : bits(8) = FPConvertFP8{8, 32}(element2, FPCR(), FPMR());
        result = SetElem{VL, 8}(result, 1*elements + e, res2);
        let res3 : bits(8) = FPConvertFP8{8, 32}(element3, FPCR(), FPMR());
        result = SetElem{VL, 8}(result, 2*elements + e, res3);
        let res4 : bits(8) = FPConvertFP8{8, 32}(element4, FPCR(), FPMR());
        result = SetElem{VL, 8}(result, 3*elements + e, res4);
    end;
    Z{VL}(d) = result;

</div>
