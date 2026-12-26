##### ​C8.2.189
FDOT (4-way, vectors)

##### C8.2.189 FDOT (4-way, vectors)

8-bit floating-point dot product to single-precision

This instruction calculates the fused sum-of-products of a group of four 8-bit floating-point values in the 32-bit elements of the first source and second source vectors. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE)</sup>, before being added without intermediate rounding to the corresponding single-precision element of the destination vector.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

###### SVE2

###### ((FEAT_SVE2 && FEAT_FP8DOT4) \|\| FEAT_SSVE_FP8DOT4)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b00e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b00e" />

</div>

###### Encoding

<div>

    FDOT  <Zda>.S, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !HaveSVE2FP8DOT4() then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fdot_z32_zz8z8_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fdot_z32_zz8z8_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fdot_z32_zz8z8_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckFPMREnabled();
    if IsFeatureImplemented(FEAT_SSVE_FP8DOT4) && IsFeatureImplemented(FEAT_FP8DOT4) then
        CheckSVEEnabled();
    elsif IsFeatureImplemented(FEAT_FP8DOT4) then
        CheckNonStreamingSVEEnabled();
    else
        CheckStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 32;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let op1 : bits(32) = GetElem{32, VL}(operand1, e);
        let op2 : bits(32) = GetElem{32, VL}(operand2, e);
        var sum : bits(32) = GetElem{32, VL}(operand3, e);
        sum = FP8DotAddFP{32, 32}(sum, op1, op2, FPCR(), FPMR());
        result = SetElem{VL, 32}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
