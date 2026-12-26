##### ​C7.2.9
AESIMC

##### C7.2.9 AESIMC

AES inverse mix columns

This instruction reads a 16-byte state array from the source vector and performs a single round of the InvMixColumns() transformation on the state array in accordance with the AES standard. The updated state array is placed in the destination vector.

###### Advanced SIMD

###### (FEAT_AES)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a288?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a288" />

</div>

###### Encoding

<div>

    AESIMC  <Vd>.16B, <Vn>.16B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AES) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_aesimc_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_aesimc_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(128) = V{128}(n);
    V{128}(d) = AESInvMixColumns(operand);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
