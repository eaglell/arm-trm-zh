##### ​C7.2.450
URSRA

##### C7.2.450 URSRA

Unsigned rounding shift right and accumulate (immediate)

This instruction reads each vector element in the source SIMD&FP register, right shifts each result by an immediate value, and accumulates the final results with the vector elements of the destination SIMD&FP register. All the values in this instruction are unsigned integer values. The results are rounded. For truncated results, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-458-USRA?lang=en#isa_usra_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-458-USRA?lang=en#isa_usra_advsimd">USRA</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-450-URSRA?lang=en#isa_ursra_advsimd_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-450-URSRA?lang=en#isa_ursra_advsimd_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-450-URSRA?lang=en#isa_ursra_advsimd_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-450-URSRA?lang=en#isa_ursra_advsimd_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a525?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a525" />

</div>

###### Encoding

<div>

    URSRA  D<d>, D<n>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh[3] != ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 64;
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let shift : integer = esize * 2 - UInt(immh::immb);
    let unsigned : boolean = TRUE;
    let round : boolean = TRUE;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac9f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac9f" />

</div>

###### Encoding

<div>

    URSRA  <Vd>.<T>, <Vn>.<T>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh[3]::Q == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << HighestSetBitNZ(immh);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let shift : integer = esize * 2 - UInt(immh::immb);
    let unsigned : boolean = TRUE;
    let round : boolean = TRUE;

</div>

###### Assembler Symbols

\<d\>  
<a href="" id="isa_ursra_advsimd_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_ursra_advsimd_n__2">​</a>

Is the number of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<shift\>  
<a href="" id="isa_ursra_advsimd_r_128uintimmhimmb">​</a>

For the “Scalar” variant: is the right shift amount, in the range 1 to 64, encoded as `128 - UInt("immh:immb")`.

<a href="" id="isa_ursra_advsimd_immh_shift__4">​</a>

For the “Vector” variant: is the right shift amount, in the range 1 to the element width in bits, encoded in “immh:immb”:

| **immh** | **\<shift\>**           |
|----------|-------------------------|
| `0001`   | `16 - UInt(immh:immb)`  |
| `001x`   | `32 - UInt(immh:immb)`  |
| `01xx`   | `64 - UInt(immh:immb)`  |
| `1xxx`   | `128 - UInt(immh:immb)` |

<!-- -->

\<Vd\>  
<a href="" id="isa_ursra_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ursra_advsimd_t_option__15">​</a>

Is an arrangement specifier, encoded in “immh:Q”:

| **immh** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `0001`   | `0`   | `8B`       |
| `0001`   | `1`   | `16B`      |
| `001x`   | `0`   | `4H`       |
| `001x`   | `1`   | `8H`       |
| `01xx`   | `0`   | `2S`       |
| `01xx`   | `1`   | `4S`       |
| `1xxx`   | `0`   | `RESERVED` |
| `1xxx`   | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_ursra_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize)  = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(d);
    var result : bits(datasize);
    var element : integer;
    for e = 0 to elements-1 do
        let opelt : bits(esize) = GetElem{esize, datasize}(operand, e);
        if unsigned then
            element = RShr(UInt(opelt), shift, round);
        else
            element = RShr(SInt(opelt), shift, round);
        end;
        let op2elt : bits(esize) = GetElem{esize, datasize}(operand2, e);
        result = SetElem{datasize, esize}(result, e, op2elt + element[esize-1:0]);
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
