##### ​C7.2.308
SM3PARTW2

##### C7.2.308 SM3PARTW2

SM3PARTW2

This instruction takes three 128-bit vectors from three source SIMD&FP registers and returns a 128-bit result in the destination SIMD&FP register. The result is obtained by a three-way exclusive-OR of the elements within the input vectors with some fixed rotations, see the Operation pseudocode for more information.

###### Advanced SIMD

###### (FEAT_SM3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5b9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5b9" />

</div>

###### Encoding

<div>

    SM3PARTW2  <Vd>.4S, <Vn>.4S, <Vm>.4S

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
<a href="" id="isa_sm3partw2_advsimd_vd__4">​</a>

Is the name of the SIMD&FP source and destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_sm3partw2_advsimd_vn__6">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_sm3partw2_advsimd_vm__7">​</a>

Is the name of the third SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let Vm : bits(128) = V{128}(m);
    let Vn : bits(128) = V{128}(n);
    let Vd : bits(128) = V{128}(d);
    var result : bits(128);
    var tmp : bits(128);
    var tmp2 : bits(32);
    tmp[127:0] = (Vn XOR
                  (ROL(Vm[127:96], 7) :: ROL(Vm[95:64], 7) :: ROL(Vm[63:32], 7) :: ROL(Vm[31:0], 7)));
    result[127:0] = Vd[127:0] XOR tmp[127:0];
    tmp2 = ROL(tmp[31:0], 15);
    tmp2 = tmp2 XOR ROL(tmp2, 15) XOR ROL(tmp2, 23);
    result[127:96] = result[127:96] XOR tmp2;
    V{128}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
