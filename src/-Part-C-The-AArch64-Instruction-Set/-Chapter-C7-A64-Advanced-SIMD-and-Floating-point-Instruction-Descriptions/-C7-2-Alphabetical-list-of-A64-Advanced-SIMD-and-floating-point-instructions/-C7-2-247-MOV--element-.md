##### ​C7.2.247
MOV (element)

##### C7.2.247 MOV (element)

Move vector element to another vector element

This instruction copies the vector element of the source SIMD&FP register to the specified vector element of the destination SIMD&FP register.

This instruction can insert data into individual elements within a SIMD&FP register without clearing the remaining bits to zero.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt">INS (element)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt">INS (element)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt">INS (element)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Advanced SIMD

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cd2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cd2" />

</div>

###### Encoding

<div>

    MOV  <Vd>.<Ts>[<index1>], <Vn>.<Ts>[<index2>]

</div>

is equivalent to

<div>

    INS  <Vd>.<Ts>[<index1>], <Vn>.<Ts>[<index2>]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_mov_ins_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ts\>  
<a href="" id="isa_mov_ins_advsimd_elt_ts_option">​</a>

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
<a href="" id="isa_mov_ins_advsimd_elt_imm5_index__5">​</a>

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
<a href="" id="isa_mov_ins_advsimd_elt_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<index2\>  
<a href="" id="isa_mov_ins_advsimd_elt_imm5_index__6">​</a>

Is the source element index encoded in “imm5:imm4”:

| **imm5** | **\<index2\>**    |
|----------|-------------------|
| `x0000`  | `RESERVED`        |
| `xxxx1`  | `UInt(imm4)`      |
| `xxx10`  | `UInt(imm4<3:1>)` |
| `xx100`  | `UInt(imm4<3:2>)` |
| `x1000`  | `UInt(imm4<3>)`   |

Unspecified bits in “imm4” are ignored but should be set to zero by an assembler.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt">INS (element)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-206-INS--element-?lang=en#isa_ins_advsimd_elt">INS (element)</a> gives the operational information for this instruction.
