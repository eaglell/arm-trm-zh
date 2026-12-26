##### ​C7.2.456
USMMLA (vector)

##### C7.2.456 USMMLA (vector)

Unsigned and signed 8-bit integer matrix multiply-accumulate to 32-bit integer (vector)

This instruction multiplies the 2x8 matrix of unsigned 8-bit integer values in the first source vector by the 8x2 matrix of signed 8-bit integer values in the second source vector. The resulting 2x2 32-bit integer matrix product is destructively added to the 32-bit integer matrix accumulator in the destination vector. This is equivalent to performing an 8-way dot product per destination element.

From Armv8.2 to Armv8.5, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.6 it is mandatory for implementations that include Advanced SIMD to support it. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.I8MM indicates whether this instruction is supported.

###### Vector

###### (FEAT_I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7b0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7b0" />

</div>

###### Encoding

<div>

    USMMLA  <Vd>.4S, <Vn>.16B, <Vm>.16B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_I8MM) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let op1_unsigned : boolean = TRUE;
    let op2_unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_usmmla_advsimd_vec_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_usmmla_advsimd_vec_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_usmmla_advsimd_vec_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(n);
    let operand2 : bits(128) = V{128}(m);
    let addend : bits(128)   = V{128}(d);
    V{128}(d) = MatMulAdd(addend, operand1, operand2, op1_unsigned, op2_unsigned);

</div>

###### Operational Information

Arm expects that the `USMMLA` (vector) instruction will deliver a peak integer multiply throughput that is at least as high as can be achieved using two `USDOT` (vector) instructions, with a goal that it should have significantly higher throughput.

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
