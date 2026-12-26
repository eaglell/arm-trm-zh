##### ​C7.2.412
UADDLV

##### C7.2.412 UADDLV

Unsigned sum long across vector

This instruction adds every vector element in the source SIMD&FP register together, and writes the scalar result to the destination SIMD&FP register. The destination scalar is twice as long as the source vector elements. All the values in this instruction are unsigned integer values.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Advanced SIMD

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5dd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5dd" />

</div>

###### Encoding

<div>

    UADDLV  <V><d>, <Vn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if size::Q == ‘100’ then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_uaddlv_advsimd_v_option">​</a>

Is the destination width specifier, encoded in “size”:

| **size** | **\<V\>**  |
|----------|------------|
| `00`     | `H`        |
| `01`     | `S`        |
| `10`     | `D`        |
| `11`     | `RESERVED` |

<!-- -->

\<d\>  
<a href="" id="isa_uaddlv_advsimd_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_uaddlv_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<T\>  
<a href="" id="isa_uaddlv_advsimd_t_option__3">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `00`     | `0`   | `8B`       |
| `00`     | `1`   | `16B`      |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `RESERVED` |
| `10`     | `1`   | `4S`       |
| `11`     | `x`   | `RESERVED` |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize) = V{datasize}(n);
    var opelt : bits(esize) = operand[0+:esize];
    var sum : integer = if unsigned then UInt(opelt) else SInt(opelt);
    for e = 1 to elements-1 do
        opelt = GetElem{esize, datasize}(operand, e);
        let element : integer = if unsigned then UInt(opelt) else SInt(opelt);
        sum = sum + element;
    end;
    V{2*esize}(d) = sum[2*esize-1:0];

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
