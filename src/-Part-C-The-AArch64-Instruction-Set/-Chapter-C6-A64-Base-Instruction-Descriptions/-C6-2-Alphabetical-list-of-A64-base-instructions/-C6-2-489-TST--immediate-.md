##### ​C6.2.489
TST (immediate)

##### C6.2.489 TST (immediate)

Test bits (immediate)

This instruction performs a bitwise AND between a register value and an immediate value, and discards the results. It updates the condition flags based on the result.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm">ANDS (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm">ANDS (immediate)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm">ANDS (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaca?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaca" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0')`

<div>

    TST  <Wn>, #<imm>

</div>

is equivalent to

<div>

    ANDS  WZR, <Wn>, #<imm>

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    TST  <Xn>, #<imm>

</div>

is equivalent to

<div>

    ANDS  XZR, <Xn>, #<imm>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wn\>  
<a href="" id="isa_tst_ands_log_imm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_tst_ands_log_imm_imm__bitmask">​</a>

Is the bitmask immediate. For encoding information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-5-Data-processing---immediate/-C3-5-3-Logical--immediate-?lang=en#chdbgeib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-5-Data-processing---immediate/-C3-5-3-Logical--immediate-?lang=en#chdbgeib">Logical (immediate)</a>.

<!-- -->

\<Xn\>  
<a href="" id="isa_tst_ands_log_imm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm">ANDS (immediate)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-16-ANDS--immediate-?lang=en#isa_ands_log_imm">ANDS (immediate)</a> gives the operational information for this instruction.
