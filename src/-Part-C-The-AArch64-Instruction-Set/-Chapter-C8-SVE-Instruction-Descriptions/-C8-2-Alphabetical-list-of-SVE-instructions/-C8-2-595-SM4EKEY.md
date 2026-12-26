##### ​C8.2.595
SM4EKEY

##### C8.2.595 SM4EKEY

SM4 key updates

This instruction reads four rounds of 32-bit input key values from each 128-bit segment of the first source vector, along with four rounds of 32-bit constants from the corresponding 128-bit segment of the second source vector. The four rounds of output key values are derived in accordance with the SM4 standard, and placed in the corresponding segments of the destination vector. This instruction is unpredicated.

ID_AA64ZFR0_EL1.SM4 indicates whether this instruction is implemented.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE_SM4)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a80?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a80" />

</div>

###### Encoding

<div>

    SM4EKEY  <Zd>.S, <Zn>.S, <Zm>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_SM4) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sm4ekey_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_sm4ekey_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sm4ekey_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let segments : integer{} = VL DIV 128;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for s = 0 to segments-1 do
        let source : bits(128) = GetElem{128, VL}(operand2, s);
        var intval : bits(32);
        var const : bits(32);
        var roundresult : bits(128) = GetElem{128, VL}(operand1, s);
        for index = 0 to 3 do
            const = GetElem{32, 128}(source, index);
            intval = roundresult[127:96] XOR roundresult[95:64] XOR roundresult[63:32] XOR const;
            for i = 0 to 3 do
                let substituted : bits(8) = Sbox(GetElem{8, 32}(intval, i));
                intval = SetElem{32, 8}(intval, i, substituted);
            end;
            intval = intval XOR ROL(intval, 13) XOR ROL(intval, 23);
            intval = intval XOR roundresult[31:0];
            roundresult = SetElem{128, 32}(roundresult, 0, GetElem{32, 128}(roundresult, 1));
            roundresult = SetElem{128, 32}(roundresult, 1, GetElem{32, 128}(roundresult, 2));
            roundresult = SetElem{128, 32}(roundresult, 2, GetElem{32, 128}(roundresult, 3));
            roundresult = SetElem{128, 32}(roundresult, 3, intval);
        end;
        result = SetElem{VL, 128}(result, s, roundresult);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
