##### ​C6.2.72 CBLE
(register)

##### C6.2.72 CBLE (register)

Compare signed less than or equal to register and branch

This instruction compares the signed values in two registers, and conditionally branches to a label at a PC-relative offset if the second value is less than or equal to the first. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This is a pseudo-instruction of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs">CB&lt;cc&gt; (register)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs">CB&lt;cc&gt; (register)</a>.
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs">CB&lt;cc&gt; (register)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Branch

###### (FEAT_CMPBR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b35?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b35" />

</div>

###### Encoding for the 32-bit greater than or equal variant

Applies when `(sf == '0')`

<div>

    CBLE  <Wm>, <Wt>, <label>

</div>

is equivalent to

<div>

    CBGE  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 64-bit greater than or equal variant

Applies when `(sf == '1')`

<div>

    CBLE  <Xm>, <Xt>, <label>

</div>

is equivalent to

<div>

    CBGE  <Xt>, <Xm>, <label>

</div>

###### Assembler Symbols

\<Wm\>  
<a href="" id="isa_cble_regs_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_cble_regs_wtorwzr">​</a>

Is the 32-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<label\>  
<a href="" id="isa_cble_regs_imm9_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as “imm9” times 4.

<!-- -->

\<Xm\>  
<a href="" id="isa_cble_regs_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_cble_regs_xtorxzr">​</a>

Is the 64-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-63-CB-cc---register-?lang=en#isa_cbcc_regs">CB&lt;cc&gt; (register)</a> gives the operational pseudocode for this instruction.
