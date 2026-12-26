##### ​C6.2.64 CBGE
(immediate)

##### C6.2.64 CBGE (immediate)

Compare signed greater than or equal to immediate and branch

This instruction compares the signed value in a register with an immediate, and conditionally branches to a label at a PC-relative offset if the register value is greater than or equal to the immediate. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This is a pseudo-instruction of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm">CB&lt;cc&gt; (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm">CB&lt;cc&gt; (immediate)</a>.
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm">CB&lt;cc&gt; (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Branch

###### (FEAT_CMPBR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b3a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b3a" />

</div>

###### Encoding for the 32-bit greater than variant

Applies when `(sf == '0')`

<div>

    CBGE  <Wt>, #<immp1>, <label>

</div>

is equivalent to

<div>

    CBGT  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit greater than variant

Applies when `(sf == '1')`

<div>

    CBGE  <Xt>, #<immp1>, <label>

</div>

is equivalent to

<div>

    CBGT  <Xt>, #<imm>, <label>

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_cbge_imm_wtorwzr">​</a>

Is the 32-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<immp1\>  
<a href="" id="isa_cbge_imm_immp1_cbr">​</a>

Is an unsigned immediate, in the range 1 to 64, encoded as “imm6” plus 1.

<!-- -->

\<label\>  
<a href="" id="isa_cbge_imm_imm9_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as “imm9” times 4.

<!-- -->

\<Xt\>  
<a href="" id="isa_cbge_imm_xtorxzr">​</a>

Is the 64-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-62-CB-cc---immediate-?lang=en#isa_cbcc_imm">CB&lt;cc&gt; (immediate)</a> gives the operational pseudocode for this instruction.
