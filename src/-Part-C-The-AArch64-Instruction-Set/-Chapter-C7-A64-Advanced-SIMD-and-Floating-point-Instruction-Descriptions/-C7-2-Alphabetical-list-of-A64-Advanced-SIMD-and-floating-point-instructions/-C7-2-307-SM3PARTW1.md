##### ​C7.2.307
SM3PARTW1

##### C7.2.307 SM3PARTW1

SM3PARTW1

This instruction takes three 128-bit vectors from the three source SIMD&FP registers and returns a 128-bit result in the destination SIMD&FP register. The result is obtained by a three-way exclusive-OR of the elements within the input vectors with some fixed rotations, see the Operation pseudocode for more information.

###### Advanced SIMD

###### (FEAT_SM3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2b6?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2b6" />

</div>

###### Encoding

<div>

    SM3PARTW1  <Vd>.4S, <Vn>.4S, <Vm>.4S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SM3) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_sm3partw1_advsimd_vd__4">​</a>

Is the name of the SIMD&FP source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_sm3partw1_advsimd_vn__6">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_sm3partw1_advsimd_vm__7">​</a>

Is the name of the third SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let Vm : bits(128) = V{128}(m);
    let Vn : bits(128) = V{128}(n);
    let Vd : bits(128) = V{128}(d);
    var result : bits(128);
    result[95:0] = (Vd XOR Vn)[95:0] XOR (ROL(Vm[127:96], 15)::ROL(Vm[95:64], 15)::ROL(Vm[63:32], 15));
    for i = 0 to 3 do
        if i == 3 then
            result[127:96] = (Vd XOR Vn)[127:96] XOR ROL(result[31:0], 15);
        end;
        result[(32*i)+31:(32*i)] = (result[32*i+31:(32*i)] XOR ROL(result[32*i+31:(32*i)], 15) XOR
                                    ROL(result[32*i+31:(32*i)], 23));
    end;
    V{128}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
