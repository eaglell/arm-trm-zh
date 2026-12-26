##### ​C7.2.8
AESE

##### C7.2.8 AESE

AES single round encryption

This instruction reads a 16-byte state array from the first source vector, together with a round key from the second source vector. The state array undergoes a single round of the AddRoundKey(), ShiftRows(), and SubBytes() transformations in accordance with the AES standard. The updated state array is destructively placed in the first source vector.

###### Advanced SIMD

###### (FEAT_AES)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6bc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6bc" />

</div>

###### Encoding

<div>

    AESE  <Vd>.16B, <Vn>.16B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AES) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_aese_advsimd_vd__4">​</a>

Is the name of the SIMD&FP source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_aese_advsimd_vn__6">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(128) = V{128}(d);
    let operand2 : bits(128) = V{128}(n);
    var result : bits(128) = operand1 XOR operand2;
    result = AESShiftRows(result);
    V{128}(d) = AESSubBytes(result);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
