##### ​C7.2.419
UDOT (by element)

##### C7.2.419 UDOT (by element)

Dot product unsigned arithmetic (vector, by element)

This instruction performs the dot product of the four 8-bit elements in each 32-bit element of the first source register with the four 8-bit elements of an indexed 32-bit element in the second source register, accumulating the result into the corresponding 32-bit element of the destination register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

In Armv8.2 and Armv8.3, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.4 it is mandatory for all implementations to support it.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-85-ID-AA64ISAR0-EL1--AArch64-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_aa64isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-85-ID-AA64ISAR0-EL1--AArch64-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_aa64isar0_el1">ID_AA64ISAR0_EL1</a>.DP indicates whether this instruction is supported.

###### Vector

###### (FEAT_DotProd)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b361?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b361" />

</div>

###### Encoding

<div>

    UDOT  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.4B[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_DotProd) then EndOfDecode(Decode_UNDEF); end;
    if size  != ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(M::Rm);
    let index : integer{} = UInt(H::L);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_udot_advsimd_elt_vd__3">​</a>

Is the name of the SIMD&FP third source and destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_udot_advsimd_elt_ta_option__6">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `2S`       |
| `1`   | `4S`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_udot_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_udot_advsimd_elt_tb_option__7">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Tb\>** |
|-------|------------|
| `0`   | `8B`       |
| `1`   | `16B`      |

<!-- -->

\<Vm\>  
<a href="" id="isa_udot_advsimd_elt_m_rm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “M:Rm” fields.

<!-- -->

\<index\>  
<a href="" id="isa_udot_advsimd_elt_index__12">​</a>

Is the element index, encoded in the “H:L” fields.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(128) = V{128}(m);
    var result : bits(datasize) = V{datasize}(d);
    for e = 0 to elements-1 do
        var sum : integer = 0;
        for i = 0 to 3 do
            let op1elt : bits(esize DIV 4) = GetElem{esize DIV 4, datasize}(operand1, 4 * e + i);
            let element1 : integer = UInt(op1elt);
            let op2elt : bits(esize DIV 4) = GetElem{esize DIV 4, 128}(operand2, 4 * index + i);
            let element2 : integer = UInt(op2elt);
            sum = sum + element1 * element2;
        end;
        let res : bits(esize) = GetElem{esize, datasize}(result, e);
        result = SetElem{datasize, esize}(result, e, res + sum);
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
