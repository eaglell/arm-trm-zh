##### ​C8.2.178
FCVTNB

##### C8.2.178 FCVTNB

Single-precision convert to interleaved 8-bit floating-point (bottom)

This instruction converts each single-precision element of the pair of source vectors to 8-bit floating-point while scaling the value by 2<sup>SInt(FPMR.NSCALE)</sup>, and places the two-way interleaved results in the corresponding even-numbered 8-bit elements of the destination vector, zeroing the odd-numbered elements. The 8-bit floating-point encoding format is selected by `FPMR.F8D`.

This instruction is unpredicated.

###### SVE2

###### ((FEAT_SVE2 \|\| FEAT_SME2) && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aeef?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aeef" />

</div>

###### Encoding

<div>

    FCVTNB  <Zd>.B, { <Zn1>.S-<Zn2>.S }

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
          !IsFeatureImplemented(FEAT_FP8)) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvtnb_z8_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fcvtnb_z8_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fcvtnb_z8_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

###### Operation

<div>

    CheckFPMREnabled();
    if IsFeatureImplemented(FEAT_SME2) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 32;
    var result : bits(VL);
    let operand1 : bits(VL) = Z{VL}(n+0);
    let operand2 : bits(VL) = Z{VL}(n+1);
    for e = 0 to elements-1 do
        let element1 : bits(32) = GetElem{32, VL}(operand1, e);
        let element2 : bits(32) = GetElem{32, VL}(operand2, e);
        let res1 : bits(8) = FPConvertFP8{8, 32}(element1, FPCR(), FPMR());
        let res2 : bits(8) = FPConvertFP8{8, 32}(element2, FPCR(), FPMR());
        result = SetElem{VL, 16}(result, 2*e + 0, ZeroExtend{16}(res1));
        result = SetElem{VL, 16}(result, 2*e + 1, ZeroExtend{16}(res2));
    end;
    Z{VL}(d) = result;

</div>
