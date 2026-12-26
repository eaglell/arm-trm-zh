##### ​C7.2.155
FMMLA (non-widening)

##### C7.2.155 FMMLA (non-widening)

Half-precision matrix multiply-accumulate

This instruction multiplies the 2x2 matrix of half-precision values in each 64-bit segment of the first source vector by the 2x2 matrix of half-precision values in the corresponding 64-bit segment of the second source vector. The products are rounded before they are summed to generate the sum-of-products, and the sum-of-products is rounded before accumulation into the 2x2 half-precision matrix in the corresponding 64-bit segment of the destination vector. This is equivalent to performing a 2-way dot product per destination element.

###### Advanced SIMD

###### (FEAT_F16MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a597?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a597" />

</div>

###### Encoding

<div>

    FMMLA  <Vd>.8H, <Vn>.8H, <Vm>.8H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F16MM) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmmla_advsimd_fp16fp16_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_fmmla_advsimd_fp16fp16_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fmmla_advsimd_fp16fp16_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(128) = V{128}(d);
    var result : bits(128);
    for s = 0 to 1 do
        let op1 : bits(64) = GetElem{64, 128}(operand1, s);
        let op2 : bits(64) = GetElem{64, 128}(operand2, s);
        let acc : bits(64) = GetElem{64, 128}(operand3, s);
        let sum : bits(64) = FPMatMulAdd{64}(acc, op1, op2, 16, FPCR());
        result = SetElem{128, 64}(result, s, sum);
    end;
    V{128}(d) = result;

</div>
