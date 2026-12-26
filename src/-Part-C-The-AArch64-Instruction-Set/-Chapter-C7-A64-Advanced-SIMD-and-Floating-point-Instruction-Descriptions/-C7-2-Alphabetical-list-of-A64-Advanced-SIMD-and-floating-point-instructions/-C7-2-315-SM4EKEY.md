##### ​C7.2.315
SM4EKEY

##### C7.2.315 SM4EKEY

SM4 key

This instruction takes an input as a 128-bit vector from the first source SIMD&FP register and a 128-bit constant from the second SIMD&FP register. It derives four iterations of the output key, in accordance with the SM4 standard, returning the 128-bit result to the destination SIMD&FP register.

###### Advanced SIMD

###### (FEAT_SM4)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1df?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1df" />

</div>

###### Encoding

<div>

    SM4EKEY  <Vd>.4S, <Vn>.4S, <Vm>.4S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SM4) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_sm4ekey_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_sm4ekey_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_sm4ekey_advsimd_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let Vm : bits(128) = V{128}(m);
    var intval : bits(32);
    var const : bits(32);
    var roundresult : bits(128) = V{128}(n);
    for index = 0 to 3 do
        const = GetElem{32, 128}(Vm, index);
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
    V{128}(d) = roundresult;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
