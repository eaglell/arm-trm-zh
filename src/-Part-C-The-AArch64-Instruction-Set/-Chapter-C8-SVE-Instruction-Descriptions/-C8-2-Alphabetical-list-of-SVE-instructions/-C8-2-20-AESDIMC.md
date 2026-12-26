##### ​C8.2.20
AESDIMC

##### C8.2.20 AESDIMC

Multi-vector AES single round decryption and inverse mix columns

This instruction reads a 16-byte state array from each 128-bit segment of the two or four first source vectors, together with a round key from the indexed 128-bit segment of the corresponding 512-bit portion of the second source vector. Each state array undergoes a single round of the AddRoundKey(), InvShiftRows(), InvSubBytes(), and InvMixColumns() transformations in accordance with the AES standard. Each updated state array is destructively placed in the corresponding segment of the two or four first source vectors.

When the vector length is less than 512 bits, the most significant bits of the index are ignored to select the indexed 128-bit segment of the second source vector. This instruction is unpredicated.

This instruction is legal when executed in Streaming SVE mode if both FEAT_SSVE_AES and FEAT_SVE_AES2 are implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-20-AESDIMC?lang=en#isa_aesdimc_mz_zzi_iclass_two_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-20-AESDIMC?lang=en#isa_aesdimc_mz_zzi_iclass_two_registers">Two registers</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-20-AESDIMC?lang=en#isa_aesdimc_mz_zzi_iclass_four_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-20-AESDIMC?lang=en#isa_aesdimc_mz_zzi_iclass_four_registers">Four registers</a>

###### Two registers

###### (FEAT_SVE_AES2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ff1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ff1" />

</div>

###### Encoding

<div>

    AESDIMC  { <Zdn1>.B-<Zdn2>.B }, { <Zdn1>.B-<Zdn2>.B }, <Zm>.Q[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_AES2) then EndOfDecode(Decode_UNDEF); end;
    let m : integer = UInt(Zm);
    let dn : integer = UInt(Zdn::‘0’);
    var index : integer = UInt(i2);
    let nreg : integer{} = 2;

</div>

###### Four registers

###### (FEAT_SVE_AES2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b130?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b130" />

</div>

###### Encoding

<div>

    AESDIMC  { <Zdn1>.B-<Zdn4>.B }, { <Zdn1>.B-<Zdn4>.B }, <Zm>.Q[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_AES2) then EndOfDecode(Decode_UNDEF); end;
    let m : integer = UInt(Zm);
    let dn : integer = UInt(Zdn::‘00’);
    var index : integer = UInt(i2);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Zdn1\>  
<a href="" id="isa_aesdimc_mz_zzi_zdn1">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 2.

<a href="" id="isa_aesdimc_mz_zzi_zdn1__2">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 4.

<!-- -->

\<Zdn2\>  
<a href="" id="isa_aesdimc_mz_zzi_zdn2">​</a>

Is the name of the second scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_aesdimc_mz_zzi_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<index\>  
<a href="" id="isa_aesdimc_mz_zzi_index_aes">​</a>

Is the round key index, in the range 0 to 3, encoded in the “i2” field.

<!-- -->

\<Zdn4\>  
<a href="" id="isa_aesdimc_mz_zzi_zdn4">​</a>

Is the name of the fourth scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 4 plus 3.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SSVE_AES) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    if VL == 128 then index = 0; end;
    if VL == 256 then index = index MOD 2; end;
    let segments : integer{} = VL DIV 128;
    let operand2 : bits(VL) = Z{VL}(m);
    var results : array [[4]] of bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(dn + r);
        for s = 0 to segments-1 do
            let keyindex : integer = (s - s MOD 4) + index;
            let res : bits(128) = GetElem{128, VL}(operand1, s) XOR
                                  GetElem{128, VL}(operand2, keyindex);
            let round_result : bits(128) = AESInvMixColumns(AESInvSubBytes(AESInvShiftRows(res)));
            results[[r]] = SetElem{VL, 128}(results[[r]], s, round_result);
        end;
    end;
    for r = 0 to nreg-1 do
        Z{VL}(dn + r) = results[[r]];
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
