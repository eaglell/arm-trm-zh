##### ​C8.2.19 AESD
(vectors)

##### C8.2.19 AESD (vectors)

AES single round decryption

This instruction reads a 16-byte state array from each 128-bit segment of the first source vector, together with a round key from the corresponding 128-bit segment of the second source vector. Each state array undergoes a single round of the AddRoundKey(), InvShiftRows(), and InvSubBytes() transformations in accordance with the AES standard. Each updated state array is destructively placed in the corresponding segment of the first source vector. This instruction is unpredicated.

ID_AA64ZFR0_EL1.AES indicates whether this instruction is implemented.

This instruction is legal when executed in Streaming SVE mode if one of the following is true:

- Both FEAT_SSVE_AES and FEAT_SVE_AES are implemented.
- FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE_AES)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898ea?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898ea" />

</div>

###### Encoding

<div>

    AESD  <Zdn>.B, <Zdn>.B, <Zm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_AES) then EndOfDecode(Decode_UNDEF); end;
    let m : integer = UInt(Zm);
    let dn : integer = UInt(Zdn);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_aesd_z_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_aesd_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SSVE_AES) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let segments : integer{} = VL DIV 128;
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = operand1 XOR operand2;
    for s = 0 to segments-1 do
        let res : bits(128) = GetElem{128, VL}(result, s);
        let round_result : bits(128) = AESInvSubBytes(AESInvShiftRows(res));
        result = SetElem{VL, 128}(result, s, round_result);
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
