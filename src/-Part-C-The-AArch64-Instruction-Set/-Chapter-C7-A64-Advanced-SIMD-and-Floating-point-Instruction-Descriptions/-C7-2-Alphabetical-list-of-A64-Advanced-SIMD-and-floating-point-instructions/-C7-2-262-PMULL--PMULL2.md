##### ​C7.2.262
PMULL, PMULL2

##### C7.2.262 PMULL, PMULL2

Polynomial multiply long

This instruction multiplies corresponding elements in the lower or upper half of the vectors of the two source SIMD&FP registers, places the results in a vector, and writes the vector to the destination SIMD&FP register. The destination vector elements are twice as long as the elements that are multiplied.

For information about multiplying polynomials, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic">Polynomial arithmetic over {0, 1}</a>.

The `PMULL` instruction extracts each source vector from the lower half of each source register. The `PMULL2` instruction extracts each source vector from the upper half of each source register.

The `PMULL` and `PMULL2` variants that operate on 64-bit source elements are defined only when FEAT_PMULL is implemented.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Three registers, not all the same type

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af65?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af65" />

</div>

###### Encoding

<div>

    PMULL{2}  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘01’ || size == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if size == ‘11’ && !IsFeatureImplemented(FEAT_PMULL) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64;
    let part : integer = UInt(Q);
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_pmull_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_pmull_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_pmull_advsimd_ta_option__5">​</a>

Is an arrangement specifier, encoded in “size”:

| **size** | **\<Ta\>** |
|----------|------------|
| `00`     | `8H`       |
| `01`     | `RESERVED` |
| `10`     | `RESERVED` |
| `11`     | `1Q`       |

The ‘1Q’ arrangement is only allocated in an implementation that includes the Cryptographic Extension, and is otherwise RESERVED.

<!-- -->

\<Vn\>  
<a href="" id="isa_pmull_advsimd_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_pmull_advsimd_tb_option__5">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<Tb\>** |
|----------|-------|------------|
| `00`     | `0`   | `8B`       |
| `00`     | `1`   | `16B`      |
| `01`     | `x`   | `RESERVED` |
| `10`     | `x`   | `RESERVED` |
| `11`     | `0`   | `1D`       |
| `11`     | `1`   | `2D`       |

<!-- -->

\<Vm\>  
<a href="" id="isa_pmull_advsimd_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = Vpart{datasize}(n, part);
    let operand2 : bits(datasize) = Vpart{datasize}(m, part);
    var result : bits(2*datasize);
    var element1 : bits(esize);
    var element2 : bits(esize);
    for e = 0 to elements-1 do
        element1 = GetElem{esize, datasize}(operand1, e);
        element2 = GetElem{esize, datasize}(operand2, e);
        let product : bits(2*esize) = PolynomialMult{esize, esize}(element1, element2);
        result = SetElem{2*datasize, 2*esize}(result, e, product);
    end;
    V{2*datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
