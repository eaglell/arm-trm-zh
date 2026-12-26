##### ​C7.2.364
SSHLL, SSHLL2

##### C7.2.364 SSHLL, SSHLL2

Signed shift left long (immediate)

This instruction reads each vector element from the source SIMD&FP register, left shifts each vector element by the specified shift amount, places the result into a vector, and writes the vector to the destination SIMD&FP register. The destination vector elements are twice as long as the source vector elements. All the values in this instruction are signed integer values.

The `SSHLL` instruction extracts vector elements from the lower half of the source register. The `SSHLL2` instruction extracts vector elements from the upper half of the source register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-400-SXTL--SXTL2?lang=en#isa_sxtl_sshll_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-400-SXTL--SXTL2?lang=en#isa_sxtl_sshll_advsimd">SXTL, SXTL2</a>.

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bb5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bb5" />

</div>

###### Encoding

<div>

    SSHLL{2}  <Vd>.<Ta>, <Vn>.<Tb>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh[3] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << HighestSetBitNZ(immh[2:0]);
    let datasize : integer{} = 64;
    let part : integer = UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let shift : integer = UInt(immh::immb) - esize;
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_sshll_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_sshll_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_sshll_advsimd_ta_option">​</a>

Is an arrangement specifier, encoded in “immh”:

| **immh** | **\<Ta\>** |
|----------|------------|
| `0001`   | `8H`       |
| `001x`   | `4S`       |
| `01xx`   | `2D`       |
| `1xxx`   | `RESERVED` |

<!-- -->

\<Vn\>  
<a href="" id="isa_sshll_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sshll_advsimd_tb_option">​</a>

Is an arrangement specifier, encoded in “immh:Q”:

| **immh** | **Q** | **\<Tb\>** |
|----------|-------|------------|
| `0001`   | `0`   | `8B`       |
| `0001`   | `1`   | `16B`      |
| `001x`   | `0`   | `4H`       |
| `001x`   | `1`   | `8H`       |
| `01xx`   | `0`   | `2S`       |
| `01xx`   | `1`   | `4S`       |
| `1xxx`   | `x`   | `RESERVED` |

<!-- -->

\<shift\>  
<a href="" id="isa_sshll_advsimd_immh_shift__8">​</a>

Is the left shift amount, in the range 0 to the source element width in bits minus 1, encoded in “immh:immb”:

| **immh** | **\<shift\>**          |
|----------|------------------------|
| `0001`   | `UInt(immh:immb) - 8`  |
| `001x`   | `UInt(immh:immb) - 16` |
| `01xx`   | `UInt(immh:immb) - 32` |
| `1xxx`   | `RESERVED`             |

###### Alias Conditions

| **Alias**     | **Is preferred when**                  |
|---------------|----------------------------------------|
| `SXTL, SXTL2` | `immb == '000' && BitCount(immh) == 1` |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize) = Vpart{datasize}(n, part);
    var result : bits(datasize*2);
    for e = 0 to elements-1 do
        let opelt : bits(esize) = GetElem{esize, datasize}(operand, e);
        let element : integer = if unsigned then UInt(opelt) else SInt(opelt);
        result = SetElem{datasize*2, 2*esize}(result, e, (element << shift)[2*esize-1:0]);
    end;
    V{datasize*2}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
