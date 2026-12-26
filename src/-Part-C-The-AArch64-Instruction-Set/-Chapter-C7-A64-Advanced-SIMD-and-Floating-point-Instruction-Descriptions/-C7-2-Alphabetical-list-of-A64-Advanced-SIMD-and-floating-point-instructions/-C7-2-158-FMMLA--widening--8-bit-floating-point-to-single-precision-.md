##### ​C7.2.158
FMMLA (widening, 8-bit floating-point to
single-precision)

##### C7.2.158 FMMLA (widening, 8-bit floating-point to single-precision)

8-bit floating-point matrix multiply-accumulate to single-precision

This instruction multiplies the 2×8 matrix of 8-bit floating-point values in the first source vector by the 8×2 matrix of 8-bit floating-point values in the second source vector. The result is calculated as a fused sum-of-products using eight adjacent 8-bit floating-point values from each of the source vectors. The unrounded sum-of-products is scaled by 2<sup>-UInt(FPMR.LSCALE)</sup> before being added without intermediate rounding to the 2x2 single-precision matrix in the destination vector. This is equivalent to performing an 8-way dot product per destination element.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a>.F8S2.

###### Advanced SIMD

###### (FEAT_F8F32MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89af2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89af2" />

</div>

###### Encoding

<div>

    FMMLA  <Vd>.4S, <Vn>.16B, <Vm>.16B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F8F32MM) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmmla_fp8fp32_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_fmmla_fp8fp32_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fmmla_fp8fp32_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    CheckFPMREnabled();
    AArch64_CheckFPAdvSIMDEnabled();
    let op1 : bits(128) = V{128}(n);
    let op2 : bits(128) = V{128}(m);
    let acc : bits(128) = V{128}(d);
    V{128}(d) = FP8MatMulAddFP{128}(acc, op1, op2, 8, FPCR(), FPMR());

</div>
