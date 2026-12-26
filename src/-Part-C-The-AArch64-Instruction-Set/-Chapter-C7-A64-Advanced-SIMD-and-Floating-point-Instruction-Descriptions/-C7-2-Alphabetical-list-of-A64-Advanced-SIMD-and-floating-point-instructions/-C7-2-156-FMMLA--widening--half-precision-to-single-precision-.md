##### ​C7.2.156
FMMLA (widening, half-precision to single-precision)

##### C7.2.156 FMMLA (widening, half-precision to single-precision)

Half-precision matrix multiply-accumulate to single-precision

This instruction multiplies the 2×4 matrix of half-precision values in the first source vector by the 4×2 matrix of half-precision values in the second source vector. The result is calculated as a sum of two fused sum-of-products using two pairs of adjacent half-precision values from each of the source vectors. Each sum-of-products is rounded before accumulation into the 2×2 matrix of single-precision results in the destination vector. This is equivalent to performing a 4-way dot product per destination element.

###### Advanced SIMD

###### (FEAT_F16F32MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a132?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a132" />

</div>

###### Encoding

<div>

    FMMLA  <Vd>.4S, <Vn>.8H, <Vm>.8H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F16F32MM) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmmla_advsimd_fp16fp32_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_fmmla_advsimd_fp16fp32_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fmmla_advsimd_fp16fp32_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let op1 : bits(128) = V{128}(n);
    let op2 : bits(128) = V{128}(m);
    let acc : bits(128) = V{128}(d);
    V{128}(d) = FPMatMulAddH{128}(acc, op1, op2, FPCR());

</div>
