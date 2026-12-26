##### ​C7.2.451
USDOT (by element)

##### C7.2.451 USDOT (by element)

Dot product with unsigned and signed integers (vector, by element)

This instruction performs the dot product of the four unsigned 8-bit integer values in each 32-bit element of the first source register with the four signed 8-bit integer values in an indexed 32-bit element of the second source register, accumulating the result into the corresponding 32-bit element of the destination register.

From Armv8.2 to Armv8.5, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.6 it is mandatory for implementations that include Advanced SIMD to support it. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.I8MM indicates whether this instruction is supported.

###### Vector

###### (FEAT_I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0f9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0f9" />

</div>

###### Encoding

<div>

    USDOT  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.4B[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_I8MM) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(M::Rm);
    let i : integer{} = UInt(H::L);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV 32;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_usdot_advsimd_elt_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_usdot_advsimd_elt_ta_option__6">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `2S`       |
| `1`   | `4S`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_usdot_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_usdot_advsimd_elt_tb_option__7">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Tb\>** |
|-------|------------|
| `0`   | `8B`       |
| `1`   | `16B`      |

<!-- -->

\<Vm\>  
<a href="" id="isa_usdot_advsimd_elt_m_rm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “M:Rm” fields.

<!-- -->

\<index\>  
<a href="" id="isa_usdot_advsimd_elt_h_l">​</a>

Is the immediate index of a group of four 8-bit values, in the range 0 to 3, encoded in the “H:L” fields.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(datasize) = V{datasize}(d);
    var result : bits(datasize);
    for e = 0 to elements-1 do
        var res : bits(32) = GetElem{32, datasize}(operand3, e);
        for b = 0 to 3 do
            let op1elt : bits(8) = GetElem{8, datasize}(operand1, 4 * e + b);
            let element1 : integer = UInt(op1elt);
            let op2elt : bits(8) = GetElem{8, 128}(operand2, 4 * i + b);
            let element2 : integer = SInt(op2elt);
            res = res + element1 * element2;
        end;
        result = SetElem{datasize, 32}(result, e, res);
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
