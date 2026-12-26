##### ​C7.2.397
SUBHN, SUBHN2

##### C7.2.397 SUBHN, SUBHN2

Subtract returning high narrow

This instruction subtracts each vector element in the second source SIMD&FP register from the corresponding vector element in the first source SIMD&FP register, places the most significant half of the result into a vector, and writes the vector to the lower or upper half of the destination SIMD&FP register. All the values in this instruction are signed integer values.

The results are truncated. For rounded results, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-270-RSUBHN--RSUBHN2?lang=en#isa_rsubhn_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-270-RSUBHN--RSUBHN2?lang=en#isa_rsubhn_advsimd">RSUBHN</a>.

The `SUBHN` instruction writes the vector to the lower half of the destination register and clears the upper half. The `SUBHN2` instruction writes the vector to the upper half of the destination register without affecting the other bits of the register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Three registers, not all the same type

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89936?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89936" />

</div>

###### Encoding

<div>

    SUBHN{2}  <Vd>.<Tb>, <Vn>.<Ta>, <Vm>.<Ta>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64;
    let part : integer = UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let round : boolean = FALSE;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_subhn_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_subhn_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_subhn_advsimd_tb_option__3">​</a>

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

<!-- -->

\<Vn\>  
<a href="" id="isa_subhn_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_subhn_advsimd_ta_option__3">​</a>

Is an arrangement specifier, encoded in “size”:

| **size** | **\<Ta\>** |
|----------|------------|
| `00`     | `8H`       |
| `01`     | `4S`       |
| `10`     | `2D`       |
| `11`     | `RESERVED` |

<!-- -->

\<Vm\>  
<a href="" id="isa_subhn_advsimd_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(2*datasize) = V{2*datasize}(n);
    let operand2 : bits(2*datasize) = V{2*datasize}(m);
    var result : bits(datasize);
    var element1 : bits(2*esize);
    var element2 : bits(2*esize);
    var sum : integer;
    for e = 0 to elements-1 do
        element1 = GetElem{2*esize, 2*datasize}(operand1, e);
        element2 = GetElem{2*esize, 2*datasize}(operand2, e);
        sum = UInt(element1) - UInt(element2);
        sum = RShr(sum, esize, round);
        result = SetElem{datasize, esize}(result, e, sum[esize-1:0]);
    end;
    Vpart{datasize}(d, part) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
