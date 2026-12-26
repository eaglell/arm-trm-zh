##### ​C8.2.245
FMMLA (widening, FP8 to FP32)

##### C8.2.245 FMMLA (widening, FP8 to FP32)

8-bit floating-point matrix multiply-accumulate to single-precision

This instruction multiplies the 2×8 matrix of 8-bit floating-point values in each 128-bit segment of the first source vector by the 8×2 matrix of 8-bit floating-point values in the corresponding segment of the second source vector. The result is calculated as a fused sum-of-products using eight adjacent 8-bit floating-point values from each of the source vectors. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE)</sup>, before being added without intermediate rounding to the 2×2 single-precision matrix in the corresponding segment of the destination vector. This is equivalent to performing an 8-way dot product per destination element.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE2 && FEAT_F8F32MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af6b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af6b" />

</div>

###### Encoding

<div>

    FMMLA  <Zda>.S, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) || !IsFeatureImplemented(FEAT_F8F32MM) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fmmla_z32_zz8z8_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmmla_z32_zz8z8_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmmla_z32_zz8z8_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckFPMREnabled();
    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let segments : integer  = VL DIV 128;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for s = 0 to segments-1 do
        let op1 : bits(128) = GetElem{128, VL}(operand1, s);
        let op2 : bits(128) = GetElem{128, VL}(operand2, s);
        let addend : bits(128) = GetElem{128, VL}(operand3, s);
        var res : bits(128);
        let way : integer{} = 8;
        res = FP8MatMulAddFP{128}(addend, op1, op2, way, FPCR(), FPMR());
        result = SetElem{VL, 128}(result, s, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
