##### ​C8.2.244
FMMLA (widening, FP8 to FP16)

##### C8.2.244 FMMLA (widening, FP8 to FP16)

8-bit floating-point matrix multiply-accumulate to half-precision

This instruction multiplies the 2×4 matrix of 8-bit floating-point values in each 64-bit segment of the first source vector by the 4×2 matrix of 8-bit floating-point values in the corresponding segment of the second source vector. The result is calculated as a fused sum-of-products using four adjacent 8-bit floating-point values from each of the source vectors. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE\[3:0\])</sup>, before being added without intermediate rounding to the 2×2 half-precision matrix in the corresponding segment of the destination vector. This is equivalent to performing a 4-way dot product per destination element.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by `FPMR.F8S1` and `FPMR.F8S2` respectively.

This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE2 && FEAT_F8F16MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0f3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0f3" />

</div>

###### Encoding

<div>

    FMMLA  <Zda>.H, <Zn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) || !IsFeatureImplemented(FEAT_F8F16MM) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fmmla_z16_zz8z8_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmmla_z16_zz8z8_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmmla_z16_zz8z8_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckFPMREnabled();
    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let segments : integer  = VL DIV 64;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for s = 0 to segments-1 do
        let op1 : bits(64) = GetElem{64, VL}(operand1, s);
        let op2 : bits(64) = GetElem{64, VL}(operand2, s);
        let addend : bits(64) = GetElem{64, VL}(operand3, s);
        var res : bits(64);
        let way : integer{} = 4;
        res = FP8MatMulAddFP{64}(addend, op1, op2, way, FPCR(), FPMR());
        result = SetElem{VL, 64}(result, s, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
