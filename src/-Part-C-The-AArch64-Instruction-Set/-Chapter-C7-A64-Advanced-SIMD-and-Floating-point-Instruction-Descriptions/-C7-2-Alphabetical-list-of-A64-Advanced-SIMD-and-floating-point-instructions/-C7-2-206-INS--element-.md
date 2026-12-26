##### ​C7.2.206
INS (element)

##### C7.2.206 INS (element)

Insert vector element from another vector element

This instruction copies the vector element of the source SIMD&FP register to the specified vector element of the destination SIMD&FP register.

This instruction can insert data into individual elements within a SIMD&FP register without clearing the remaining bits to zero.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-247-MOV--element-?lang=en#isa_mov_ins_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-247-MOV--element-?lang=en#isa_mov_ins_advsimd_elt">MOV (element)</a>.

###### Advanced SIMD

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a49a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a49a" />

</div>

###### Encoding

<div>

    INS  <Vd>.<Ts>[<index1>], <Vn>.<Ts>[<index2>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x0000’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = LowestSetBitNZ(imm5[3:0]);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let dst_index : integer{} = UInt(imm5[4:size+1]);
    let src_index : integer{} = UInt(imm4[3:size]);
    let idxdsize : integer{} = 64 << UInt(imm4[3]);
    // imm4[size-1:0] is IGNORED
    let esize : integer{} = 8 << size;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_ins_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ts\>  
<a href="" id="isa_ins_advsimd_elt_ts_option">​</a>

Is an element size specifier, encoded in “imm5”:

| **imm5** | **\<Ts\>** |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `B`        |
| `xxx10`  | `H`        |
| `xx100`  | `S`        |
| `x1000`  | `D`        |

<!-- -->

\<index1\>  
<a href="" id="isa_ins_advsimd_elt_imm5_index__5">​</a>

Is the destination element index encoded in “imm5”:

| **imm5** | **\<index1\>**    |
|----------|-------------------|
| `x0000`  | `RESERVED`        |
| `xxxx1`  | `UInt(imm5<4:1>)` |
| `xxx10`  | `UInt(imm5<4:2>)` |
| `xx100`  | `UInt(imm5<4:3>)` |
| `x1000`  | `UInt(imm5<4>)`   |

<!-- -->

\<Vn\>  
<a href="" id="isa_ins_advsimd_elt_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<index2\>  
<a href="" id="isa_ins_advsimd_elt_imm5_index__6">​</a>

Is the source element index encoded in “imm5:imm4”:

| **imm5** | **\<index2\>**    |
|----------|-------------------|
| `x0000`  | `RESERVED`        |
| `xxxx1`  | `UInt(imm4)`      |
| `xxx10`  | `UInt(imm4<3:1>)` |
| `xx100`  | `UInt(imm4<3:2>)` |
| `x1000`  | `UInt(imm4<3>)`   |

Unspecified bits in “imm4” are ignored but should be set to zero by an assembler.

###### Alias Conditions

| **Alias**       | **Is preferred when** |
|-----------------|-----------------------|
| `MOV (element)` | `Unconditionally`     |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(idxdsize) = V{idxdsize}(n);
    var result : bits(128) = V{128}(d);
    let opelt : bits(esize) = GetElem{esize, idxdsize}(operand, src_index);
    result = SetElem{128, esize}(result, dst_index, opelt);
    V{128}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
