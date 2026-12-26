##### ​C7.2.248
MOV (from general)

##### C7.2.248 MOV (from general)

Move general-purpose register to a vector element

This instruction copies the contents of the source general-purpose register to the specified vector element in the destination SIMD&FP register.

This instruction can insert data into individual elements within a SIMD&FP register without clearing the remaining bits to zero.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen">INS (general)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen">INS (general)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen">INS (general)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Advanced SIMD

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898d6?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898d6" />

</div>

###### Encoding

<div>

    MOV  <Vd>.<Ts>[<index>], <R><n>

</div>

is equivalent to

<div>

    INS  <Vd>.<Ts>[<index>], <R><n>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_mov_ins_advsimd_gen_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ts\>  
<a href="" id="isa_mov_ins_advsimd_gen_ts_option">​</a>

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
<a href="" id="isa_mov_ins_advsimd_gen_imm5_index">​</a>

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
<a href="" id="isa_mov_ins_advsimd_gen_r_option__5">​</a>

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
<a href="" id="isa_mov_ins_advsimd_gen_rn_option__2">​</a>

Is the number \[0-30\] of the general-purpose source register or ZR (31), encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen">INS (general)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-207-INS--general-?lang=en#isa_ins_advsimd_gen">INS (general)</a> gives the operational information for this instruction.
