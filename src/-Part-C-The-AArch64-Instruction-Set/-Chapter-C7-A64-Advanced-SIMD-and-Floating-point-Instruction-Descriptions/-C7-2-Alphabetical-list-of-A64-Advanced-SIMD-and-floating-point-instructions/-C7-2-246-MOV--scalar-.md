##### ​C7.2.246
MOV (scalar)

##### C7.2.246 MOV (scalar)

Move vector element to scalar

This instruction duplicates the specified vector element in the SIMD&FP source register into a scalar, and writes the result to the SIMD&FP destination register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt">DUP (element)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt">DUP (element)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt">DUP (element)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a169?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a169" />

</div>

###### Encoding

<div>

    MOV  <V><d>, <Vn>.<T>[<index>]

</div>

is equivalent to

<div>

    DUP  <V><d>, <Vn>.<T>[<index>]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<V\>  
<a href="" id="isa_mov_dup_advsimd_elt_v_option__3">​</a>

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
<a href="" id="isa_mov_dup_advsimd_elt_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_mov_dup_advsimd_elt_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<T\>  
<a href="" id="isa_mov_dup_advsimd_elt_t_option__12">​</a>

Is the element width specifier, encoded in “imm5”:

| **imm5** | **\<T\>**  |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `B`        |
| `xxx10`  | `H`        |
| `xx100`  | `S`        |
| `x1000`  | `D`        |

<!-- -->

\<index\>  
<a href="" id="isa_mov_dup_advsimd_elt_imm5_index__7">​</a>

Is the element index encoded in “imm5”:

| **imm5** | **\<index\>**     |
|----------|-------------------|
| `x0000`  | `RESERVED`        |
| `xxxx1`  | `UInt(imm5<4:1>)` |
| `xxx10`  | `UInt(imm5<4:2>)` |
| `xx100`  | `UInt(imm5<4:3>)` |
| `x1000`  | `UInt(imm5<4>)`   |

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt">DUP (element)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-40-DUP--element-?lang=en#isa_dup_advsimd_elt">DUP (element)</a> gives the operational information for this instruction.
