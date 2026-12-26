##### ​C7.2.40
DUP (element)

##### C7.2.40 DUP (element)

Duplicate vector element to vector or scalar

This instruction duplicates the vector element at the specified element index in the source SIMD&FP register into a scalar or each element in a vector, and writes the result to the destination SIMD&FP register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-246-MOV--scalar-?lang=en#isa_mov_dup_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-246-MOV--scalar-?lang=en#isa_mov_dup_advsimd_elt">MOV (scalar)</a>.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6b9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6b9" />

</div>

###### Encoding

<div>

    DUP  <V><d>, <Vn>.<T>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x0000’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = LowestSetBitNZ(imm5[3:0]);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let index : integer{} = UInt(imm5[4:size+1]);
    let idxdsize : integer{} = 64 << UInt(imm5[4]);
    let esize : integer{} = 8 << size;
    let datasize : integer{} = esize;
    let elements : integer{} = 1;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a61f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a61f" />

</div>

###### Encoding

<div>

    DUP  <Vd>.<T>, <Vn>.<Ts>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x0000’ then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x1000’ && Q == ‘0’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = LowestSetBitNZ(imm5[3:0]);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let index : integer{} = UInt(imm5[4:size+1]);
    let idxdsize : integer{} = 64 << UInt(imm5[4]);
    let esize : integer{} = 8 << size;
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_dup_advsimd_elt_v_option__3">​</a>

Is the destination width specifier, encoded in “imm5”:

| **imm5** | **\<V\>**  |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `B`        |
| `xxx10`  | `H`        |
| `xx100`  | `S`        |
| `x1000`  | `D`        |

<!-- -->

\<d\>  
<a href="" id="isa_dup_advsimd_elt_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_dup_advsimd_elt_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<T\>  
<a href="" id="isa_dup_advsimd_elt_t_option__12">​</a>

For the “Scalar” variant: is the element width specifier, encoded in “imm5”:

| **imm5** | **\<T\>**  |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `B`        |
| `xxx10`  | `H`        |
| `xx100`  | `S`        |
| `x1000`  | `D`        |

<a href="" id="isa_dup_advsimd_elt_t_option__5">​</a>

For the “Vector” variant: is an arrangement specifier, encoded in “imm5:Q”:

| **imm5** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `x0000`  | `x`   | `RESERVED` |
| `xxxx1`  | `0`   | `8B`       |
| `xxxx1`  | `1`   | `16B`      |
| `xxx10`  | `0`   | `4H`       |
| `xxx10`  | `1`   | `8H`       |
| `xx100`  | `0`   | `2S`       |
| `xx100`  | `1`   | `4S`       |
| `x1000`  | `0`   | `RESERVED` |
| `x1000`  | `1`   | `2D`       |

<!-- -->

\<index\>  
<a href="" id="isa_dup_advsimd_elt_imm5_index__7">​</a> <a href="" id="isa_dup_advsimd_elt_imm5_index">​</a>

Is the element index encoded in “imm5”:

| **imm5** | **\<index\>**     |
|----------|-------------------|
| `x0000`  | `RESERVED`        |
| `xxxx1`  | `UInt(imm5<4:1>)` |
| `xxx10`  | `UInt(imm5<4:2>)` |
| `xx100`  | `UInt(imm5<4:3>)` |
| `x1000`  | `UInt(imm5<4>)`   |

<!-- -->

\<Vd\>  
<a href="" id="isa_dup_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ts\>  
<a href="" id="isa_dup_advsimd_elt_ts_option">​</a>

Is an element size specifier, encoded in “imm5”:

| **imm5** | **\<Ts\>** |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `B`        |
| `xxx10`  | `H`        |
| `xx100`  | `S`        |
| `x1000`  | `D`        |

###### Alias Conditions

| **Alias**      | **Is preferred when** |
|----------------|-----------------------|
| `MOV (scalar)` | `Unconditionally`     |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(idxdsize) = V{idxdsize}(n);
    var result : bits(datasize);
    let element : bits(esize) = GetElem{esize, idxdsize}(operand, index);
    for e = 0 to elements-1 do
        result = SetElem{datasize, esize}(result, e, element);
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
