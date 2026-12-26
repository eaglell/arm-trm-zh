##### ​C7.2.207
INS (general)

##### C7.2.207 INS (general)

Insert vector element from general-purpose register

This instruction copies the contents of the source general-purpose register to the specified vector element in the destination SIMD&FP register.

This instruction can insert data into individual elements within a SIMD&FP register without clearing the remaining bits to zero.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-248-MOV--from-general-?lang=en#isa_mov_ins_advsimd_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-248-MOV--from-general-?lang=en#isa_mov_ins_advsimd_gen">MOV (from general)</a>.

###### Advanced SIMD

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f4f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f4f" />

</div>

###### Encoding

<div>

    INS  <Vd>.<Ts>[<index>], <R><n>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x0000’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = LowestSetBitNZ(imm5[3:0]);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let index : integer{} = UInt(imm5[4:size+1]);
    let esize : integer{} = 8 << size;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_ins_advsimd_gen_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ts\>  
<a href="" id="isa_ins_advsimd_gen_ts_option">​</a>

Is an element size specifier, encoded in “imm5”:

| **imm5** | **\<Ts\>** |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `B`        |
| `xxx10`  | `H`        |
| `xx100`  | `S`        |
| `x1000`  | `D`        |

<!-- -->

\<index\>  
<a href="" id="isa_ins_advsimd_gen_imm5_index">​</a>

Is the element index encoded in “imm5”:

| **imm5** | **\<index\>**     |
|----------|-------------------|
| `x0000`  | `RESERVED`        |
| `xxxx1`  | `UInt(imm5<4:1>)` |
| `xxx10`  | `UInt(imm5<4:2>)` |
| `xx100`  | `UInt(imm5<4:3>)` |
| `x1000`  | `UInt(imm5<4>)`   |

<!-- -->

\<R\>  
<a href="" id="isa_ins_advsimd_gen_r_option__4">​</a>

Is the width specifier for the general-purpose source register, encoded in “imm5”:

| **imm5** | **\<R\>**  |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `W`        |
| `xxx10`  | `W`        |
| `xx100`  | `W`        |
| `x1000`  | `X`        |

<!-- -->

\<n\>  
<a href="" id="isa_ins_advsimd_gen_rn_option__2">​</a>

Is the number \[0-30\] of the general-purpose source register or ZR (31), encoded in the “Rn” field.

###### Alias Conditions

| **Alias**            | **Is preferred when** |
|----------------------|-----------------------|
| `MOV (from general)` | `Unconditionally`     |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let element : bits(esize) = X{esize}(n);
    var result : bits(128) = V{128}(d);
    result = SetElem{128, esize}(result, index, element);
    V{128}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
