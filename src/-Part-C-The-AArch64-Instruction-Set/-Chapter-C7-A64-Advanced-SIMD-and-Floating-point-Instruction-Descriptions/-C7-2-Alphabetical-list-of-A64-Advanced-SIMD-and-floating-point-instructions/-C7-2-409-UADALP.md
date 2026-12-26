##### ​C7.2.409
UADALP

##### C7.2.409 UADALP

Unsigned add and accumulate long pairwise

This instruction adds pairs of adjacent unsigned integer values from the vector in the source SIMD&FP register and accumulates the results with the vector elements of the destination SIMD&FP register. The destination vector elements are twice as long as the source vector elements.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a408?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a408" />

</div>

###### Encoding

<div>

    UADALP  <Vd>.<Ta>, <Vn>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV (2 * esize);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_uadalp_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_uadalp_advsimd_ta_option__8">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<Ta\>** |
|----------|-------|------------|
| `00`     | `0`   | `4H`       |
| `00`     | `1`   | `8H`       |
| `01`     | `0`   | `2S`       |
| `01`     | `1`   | `4S`       |
| `10`     | `0`   | `1D`       |
| `10`     | `1`   | `2D`       |
| `11`     | `x`   | `RESERVED` |

<!-- -->

\<Vn\>  
<a href="" id="isa_uadalp_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_uadalp_advsimd_tb_option__3">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<Tb\>** |
|----------|-------|------------|
| `00`     | `0`   | `8B`       |
| `00`     | `1`   | `16B`      |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `2S`       |
| `10`     | `1`   | `4S`       |
| `11`     | `x`   | `RESERVED` |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize) = V{datasize}(n);
    var result : bits(datasize) = V{datasize}(d);
    var sum : bits(2*esize);
    var op1 : integer;
    var op2 : integer;
    for e = 0 to elements-1 do
        let opelt : bits(esize) = GetElem{esize, datasize}(operand, 2*e+0);
        op1 = UInt(opelt);
        let opelt2 : bits(esize) = GetElem{esize, datasize}(operand, 2*e+1);
        op2 = UInt(opelt2);
        sum = (op1+op2)[2*esize-1:0];
        let res : bits(2*esize) = GetElem{2*esize, datasize}(result, e);
        result = SetElem{datasize, 2*esize}(result, e, res + sum);
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
