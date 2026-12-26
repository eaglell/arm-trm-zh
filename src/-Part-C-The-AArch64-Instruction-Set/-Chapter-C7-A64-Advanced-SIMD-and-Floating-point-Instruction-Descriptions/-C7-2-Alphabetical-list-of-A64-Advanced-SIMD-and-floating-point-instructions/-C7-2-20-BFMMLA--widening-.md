##### ​C7.2.20
BFMMLA (widening)

##### C7.2.20 BFMMLA (widening)

BFloat16 matrix multiply-accumulate to single-precision

This instruction multiplies the 2x4 matrix of BFloat16 values in the first source vector by the 4x2 matrix of BFloat16 values in the second source vector.

This instruction does the following:

- If FEAT_EBF16 is not implemented or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.EBF is 0, it performs a sum of two unfused sum-of-products using two pairs of adjacent BFloat16 values from each of the source vectors. The products are rounded before they are summed to generate each sum-of-products, and each sum-of-products is rounded before accumulation into the 2x2 matrix of single-precision results in the destination vector.

- If FEAT_EBF16 is implemented and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.EBF is 1, it performs a sum of two fused sum-of-products using two pairs of adjacent BFloat16 values from each of the source vectors. Each sum-of-products is rounded before accumulation into the 2x2 matrix of single-precision results in the destination vector.

This is equivalent to performing a 4-way dot product per destination element.

###### Advanced SIMD

###### (FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0a8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0a8" />

</div>

###### Encoding

<div>

    BFMMLA  <Vd>.4S, <Vn>.8H, <Vm>.8H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_BF16) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_bfmmla_advsimd_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_bfmmla_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_bfmmla_advsimd_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let op1 : bits(128) = V{128}(n);
    let op2 : bits(128) = V{128}(m);
    let acc : bits(128) = V{128}(d);
    V{128}(d) = BFMatMulAddH(acc, op1, op2, FPCR());

</div>

###### Operational Information

Arm expects that the `BFMMLA` instruction will deliver a peak BFloat16 multiply throughput that is at least as high as can be achieved using two `BFDOT` (vector) instructions, with a goal that it should have significantly higher throughput.
