#### ​C1.1 About the A64 instruction set

#### C1.1 About the A64 instruction set

The A64 instruction set is the instruction set supported in the AArch64 Execution state. All A64 instructions have a width of 32 bits.

The following chapters contain alphabetical lists of A64 instructions:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base">A64 Base Instruction Descriptions</a> lists all of:

  - Branch instructions, exception generating instructions, system instructions.

  - Load, store, and data-processing instructions associated with the general-purpose registers.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions?lang=en#autogen_instructions_a64_fpasimd">A64 Advanced SIMD and Floating-point Instruction Descriptions</a> lists the load, store, and data-processing instructions associated with Advanced SIMD and floating-point support.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions?lang=en#autogen_instructions_sve">SVE Instruction Descriptions</a> lists the load, store, and data-processing instructions associated with SVE support.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions?lang=en#autogen_instructions_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions?lang=en#autogen_instructions_sme">SME Instruction Descriptions</a> lists the load, store, and data-processing instructions associated with SME support.

<!-- -->

When an instruction supports more than one syntax, each syntax is an *instruction variant*. Instruction variants can occur because of differences in:

- The size or format of the operands.

- The register file used for the operands.

- The addressing mode used for load/store memory operands.

Instruction variants might also arise as the result of other factors.

Instruction variants are described in the instruction description for the individual instructions.

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C4-A64-Instruction-Set-Encoding/-C4-1-A64-instruction-set-encoding?lang=en#a64_encoding_index_top" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C4-A64-Instruction-Set-Encoding/-C4-1-A64-instruction-set-encoding?lang=en#a64_encoding_index_top">A64 instruction set encoding</a> describes the A64 encoding structure. A64 instructions have a regular bit encoding structure:

- 5-bit register operand fields at fixed positions within the instruction. For general-purpose register operands, the values 0-30 select one of 31 registers. The value 31 is used as a special case that can:

  - Indicate use of the current stack pointer, when identifying a load/store base register or in a limited set of data-processing instructions. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-2-Registers-for-instruction-processing-and-exception-handling/-D1-2-2-The-stack-pointer-registers?lang=en#babcacag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-2-Registers-for-instruction-processing-and-exception-handling/-D1-2-2-The-stack-pointer-registers?lang=en#babcacag">The stack pointer registers</a>.

  - Indicate the value zero when used as a source register operand.

  - Indicate discarding the result when used as a destination register operand.

- For Advanced SIMD and floating-point register access and SVE scalable vector register access, a 5-bit register operand field selects one of 32 registers of the appropriate type.

- Certain Advanced SIMD, SVE, and SME instructions have a register operand field smaller than 5 bits when specifying an indexed vector element or multi-vector operand, which restricts the number of vector registers that can be accessed by those operands.

- For SME instructions that access ZA tiles, ZA tile slices, or ZA array vectors, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-8-ZA-storage?lang=en#beibbjiba1">ZA storage</a>.

- Immediate bits that provide constant data-processing values or address offsets are placed in contiguous bit fields. Some calculated values in instruction variants use one or more immediate bit fields together with the secondary encoding bit fields.

<!-- -->

<!-- -->

All encodings that are not fully defined are described as unallocated. An attempt to execute an unallocated instruction is <span class="small">UNDEFINED</span>, unless the behavior is otherwise defined in this Manual.
