##### ​C7.2.12
BCAX

##### C7.2.12 BCAX

Bit clear and exclusive-OR

This instruction performs a bitwise AND between the 128-bit vector in a source SIMD&FP register and the complement of the vector in another source SIMD&FP register, then performs a bitwise exclusive-OR between the resulting vector and the vector in a third source SIMD&FP register, and writes the result to the destination SIMD&FP register.

###### Advanced SIMD

###### (FEAT_SHA3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a904?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a904" />

</div>

###### Encoding

<div>

    BCAX  <Vd>.16B, <Vn>.16B, <Vm>.16B, <Va>.16B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SHA3) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let a : integer{} = UInt(Ra);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_bcax_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_bcax_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_bcax_advsimd_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Va\>  
<a href="" id="isa_bcax_advsimd_va">​</a>

Is the name of the third SIMD&FP source register, encoded in the “Ra” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(m);
    let operand2 : bits(128) = V{128}(n);
    let operand3 : bits(128) = V{128}(a);
    V{128}(d) = operand2 XOR (operand1 AND NOT operand3);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
