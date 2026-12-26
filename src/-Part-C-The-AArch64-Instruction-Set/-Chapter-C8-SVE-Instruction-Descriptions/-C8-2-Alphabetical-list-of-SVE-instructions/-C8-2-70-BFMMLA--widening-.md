##### ​C8.2.70
BFMMLA (widening)

##### C8.2.70 BFMMLA (widening)

BFloat16 matrix multiply-accumulate to single-precision

This instruction multiplies the 2×4 matrix of BFloat16 values in each 128-bit segment of the first source vector by the 4×2 matrix of BFloat16 values in the corresponding segment of the second source vector.

This instruction does the following:

- If FEAT_EBF16 is not implemented or FPCR.EBF is 0, it performs a sum of two unfused sum-of-products using two pairs of adjacent BFloat16 values from each of the source vectors. The products are rounded before they are summed to generate each sum-of-products, and each sum-of-products is rounded before accumulation into the 2×2 matrix of single-precision results in the corresponding segment of the destination vector.

- If FEAT_EBF16 is implemented and FPCR.EBF is 1, it performs a sum of two fused sum-of-products using two pairs of adjacent BFloat16 values from each of the source vectors. Each sum-of-products is rounded before accumulation into the 2×2 matrix of single-precision results in the corresponding segment of the destination vector.

This is equivalent to performing a 4-way dot product per destination element.

This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE && FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8982f?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8982f" />

</div>

###### Encoding

<div>

    BFMMLA  <Zda>.S, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) || !IsFeatureImplemented(FEAT_BF16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfmmla_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmmla_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmmla_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let segments : integer =  VL DIV 128;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    var op1, op2 : bits(128);
    var res, addend : bits(128);
    for s = 0 to segments-1 do
        op1    = GetElem{128, VL}(operand1, s);
        op2    = GetElem{128, VL}(operand2, s);
        addend = GetElem{128, VL}(operand3, s);
        res    = BFMatMulAddH(addend, op1, op2,  FPCR());
        result = SetElem{VL, 128}(result, s, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
