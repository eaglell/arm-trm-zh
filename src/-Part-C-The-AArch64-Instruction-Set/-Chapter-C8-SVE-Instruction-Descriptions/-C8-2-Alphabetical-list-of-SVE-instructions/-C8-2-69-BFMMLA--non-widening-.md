##### ​C8.2.69
BFMMLA (non-widening)

##### C8.2.69 BFMMLA (non-widening)

BFloat16 matrix multiply-accumulate

This instruction multiplies the 2x2 matrix of BFloat16 values in each 64-bit segment of the first source vector by the 2x2 matrix of BFloat16 values in the corresponding segment of the second source vector. The products are rounded before they are summed to generate each sum-of-products, and each sum-of-products is rounded before accumulation into the 2x2 BFloat16 matrix in the corresponding segment of the destination vector. This is equivalent to performing a 2-way dot product per destination element.

This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE_B16MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a93f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a93f" />

</div>

###### Encoding

<div>

    BFMMLA  <Zda>.H, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_B16MM) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfmmla_z16_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfmmla_z16_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfmmla_z16_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let segments : integer =  VL DIV 64;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    var op1, op2 : bits(64);
    var res, addend : bits(64);
    for s = 0 to segments-1 do
        op1    = GetElem{64, VL}(operand1, s);
        op2    = GetElem{64, VL}(operand2, s);
        addend = GetElem{64, VL}(operand3, s);
        res    = BFMatMulAdd(addend, op1, op2,  FPCR());
        result = SetElem{VL, 64}(result, s, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
