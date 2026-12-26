##### ​C9.2.171
MOV (array to vector, two registers)

##### C9.2.171 MOV (array to vector, two registers)

Move two ZA single-vector groups to Z two-vector operand

This instruction operates on two ZA single-vector groups.

The single-vector group within each half of the ZA array is selected by the sum of the vector select register and offset, modulo half the number of ZA array vectors.

The `vector group` symbol `VGx2` indicates that the instruction operates on two ZA single-vector groups.

The preferred disassembly syntax uses a 64-bit element size, but an assembler should accept any element size if it is used consistently for all operands. The `vector group` symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2">MOVA (array to vector, two registers)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2">MOVA (array to vector, two registers)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2">MOVA (array to vector, two registers)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b80?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b80" />

</div>

###### Encoding

<div>

    MOV  { <Zd1>.D-<Zd2>.D }, ZA.D[<Wv>, <offs>{, VGx2}]

</div>

is equivalent to

<div>

    MOVA  { <Zd1>.D-<Zd2>.D }, ZA.D[<Wv>, <offs>{, VGx2}]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_mov_mova_mz_za2_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<Zd2\>  
<a href="" id="isa_mov_mova_mz_za2_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Wv\>  
<a href="" id="isa_mov_mova_mz_za2_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_mov_mova_mz_za2_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2">MOVA (array to vector, two registers)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-181-MOVA--array-to-vector--two-registers-?lang=en#isa_mova_mz_za2">MOVA (array to vector, two registers)</a> gives the operational information for this instruction.
