#### ​C3.3 Loads and stores - SVE, SVE2

#### C3.3 Loads and stores - SVE, SVE2

SVE vector load and store instructions transfer data in memory to or from elements of one or more vector or predicate transfer registers. SVE also includes vector prefetch instructions that provide read and write hints to the memory system. For SVE predicated load, store, and prefetch instructions, the memory element access size and type that is associated with each vector element is specified by a suffix to the instruction mnemonic, independently of the element size of the transfer registers. For example, LD1SH. The following table shows the supported instruction suffixes for SVE load, store, and prefetch instructions:

<div>

| Instruction suffix | Memory element access size and type                    |
|--------------------|--------------------------------------------------------|
| B                  | Unsigned byte                                          |
| H                  | Unsigned halfword or half-precision floating-point     |
| W                  | Unsigned word or single-precision floating-point       |
| D                  | Unsigned doubleword or double-precision floating-point |
| SB                 | Signed byte                                            |
| SH                 | Signed halfword                                        |
| SW                 | Signed word                                            |

</div>

The element size of the transfer registers is always greater than or equal to the memory element access size. When the element size of the transfer registers is strictly greater than the memory element access size, then these are referred to as unpacked data accesses. In the case of unpacked data accesses:

- For load instructions, each element access is sign-extended or zero-extended to fill the vector element, according to its memory element access size and type.

- For store instructions, each vector element is truncated to the memory element access size.

Where the vector element size and the memory element access size are the same, then these are referred to as packed data accesses. Signed access types are not supported for packed data accesses. Packed and unpacked access sizes and types relate to the vector element size of the transfer registers, as defined in the following table:

<div>

| Vector element | Packed access suffix | Unpacked access suffixes |
|----------------|----------------------|--------------------------|
| .B             | B                    | \-                       |
| .H             | H                    | B, SB                    |
| .S             | W                    | H, SH, B, SB             |
| .D             | D                    | W, SW, H, SH, B, SB      |

</div>

For gather-load and scatter-store instructions, the vector element size can only be .S or .D. This means that any non-contiguous memory element access of less than a word is unpacked. Non-contiguous memory element accesses of a word can be either packed or unpacked, depending on the vector element size.

Load, store, and prefetch instructions consist of the following:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-1-Predicated-single-vector-contiguous-element-accesses?lang=en#cegddhcdh3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-1-Predicated-single-vector-contiguous-element-accesses?lang=en#cegddhcdh3">Predicated single vector contiguous element accesses</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-2-Predicated-multiple-vector-contiguous-structure-load-store?lang=en#cegchahaf3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-2-Predicated-multiple-vector-contiguous-structure-load-store?lang=en#cegchahaf3">Predicated multiple vector contiguous structure load/store</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-3-Predicated-non-contiguous-element-accesses?lang=en#ceghhigba3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-3-Predicated-non-contiguous-element-accesses?lang=en#ceghhigba3">Predicated non-contiguous element accesses</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-4-Predicated-replicating-element-loads?lang=en#cegdcefci2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-4-Predicated-replicating-element-loads?lang=en#cegdcefci2">Predicated replicating element loads</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-5-Unpredicated-vector-register-load-store?lang=en#cegcfgbca7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-5-Unpredicated-vector-register-load-store?lang=en#cegcfgbca7">Unpredicated vector register load/store</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-6-Unpredicated-predicate-register-load-store?lang=en#cegdijifc9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-6-Unpredicated-predicate-register-load-store?lang=en#cegdijifc9">Unpredicated predicate register load/store</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-7-Non-temporal-gather-scatter?lang=en#babcaichi2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-3-Loads-and-stores---SVE--SVE2/-C3-3-7-Non-temporal-gather-scatter?lang=en#babcaichi2">Non-temporal gather/scatter</a>.

All predicated load instructions zero the Inactive elements of the destination vector, except for Non-fault loads and First-fault loads when the corresponding FFR element is FALSE. When this happens, the content of the corresponding destination vector element is <span class="small">CONSTRAINED UNPREDICTABLE</span>, as described in rule <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#ngftj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#ngftj">R<sub>NGFTJ</sub></a>.

Prefetch instructions provide hints to hardware and do not change architectural state. Therefore, a *Governing predicate* for a prefetch instruction provides an additional hint which indicates the memory locations to be prefetched. Prefetch instructions require a prefetch operation specifier. SVE prefetch instructions support all of the prefetch operations except for the PLI prefetch operand types.

Load, store, and prefetch instructions that multiply a scalar index register or an index vector element by the memory element access size specify a shift type, followed by a shift amount in bits. The shift type can be one of `LSL`, `SXTW`, or `UXTW`. The shift amount is always Log<sub>2</sub> of the memory element access size, in bytes. The shift amount defaults to zero when the memory element access size is a byte, and the shift size can be omitted. The shift type of `LSL` must be omitted if the shift amount is omitted.

When included as part of the assembler syntax for an instruction, `MUL VL` indicates that the specified immediate index value is multiplied by the size of the addressed vector or predicate in memory, measured in bytes, irrespective of predication. For a detailed description of the meaning of this assembler syntax for each instruction, see the appropriate subsection below. When used in pseudocode, the symbol `VL` represents the vector length, measured in bits.

SVE load, store, and prefetch instructions do not support pre-indexed or post-indexed addressing.
