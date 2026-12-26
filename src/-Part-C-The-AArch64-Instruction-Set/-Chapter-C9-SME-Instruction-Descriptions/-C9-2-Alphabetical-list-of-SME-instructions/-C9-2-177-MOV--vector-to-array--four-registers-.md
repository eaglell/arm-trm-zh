##### ​C9.2.177
MOV (vector to array, four registers)

##### C9.2.177 MOV (vector to array, four registers)

Move Z four-vector operand to four ZA single-vector groups

This instruction operates on four ZA single-vector groups.

The single-vector group within each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo quarter the number of ZA array vectors.

The `vector group` symbol `VGx4` indicates that the instruction operates on four ZA single-vector groups.

The preferred disassembly syntax uses a 64-bit element size, but an assembler should accept any element size if it is used consistently for all operands. The `vector group` symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4">MOVA (vector to array, four registers)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4">MOVA (vector to array, four registers)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4">MOVA (vector to array, four registers)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a940?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a940" />

</div>

###### Encoding

<div>

    MOV  ZA.D[<Wv>, <offs>{, VGx4}], { <Zn1>.D-<Zn4>.D }

</div>

is equivalent to

<div>

    MOVA  ZA.D[<Wv>, <offs>{, VGx4}], { <Zn1>.D-<Zn4>.D }

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_mov_mova_za_mz4_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_mov_mova_za_mz4_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_mov_mova_za_mz4_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn4\>  
<a href="" id="isa_mov_mova_za_mz4_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4">MOVA (vector to array, four registers)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-187-MOVA--vector-to-array--four-registers-?lang=en#isa_mova_za_mz4">MOVA (vector to array, four registers)</a> gives the operational information for this instruction.
