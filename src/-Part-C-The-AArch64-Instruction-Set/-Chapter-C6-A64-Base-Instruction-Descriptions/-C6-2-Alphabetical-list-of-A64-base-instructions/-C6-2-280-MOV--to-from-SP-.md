##### ​C6.2.280
MOV (to/from SP)

##### C6.2.280 MOV (to/from SP)

Move register value to or from SP

This instruction copies the value of a register to or from the stack pointer.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm">ADD (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm">ADD (immediate)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm">ADD (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a554?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a554" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    MOV  <Wd|WSP>, <Wn|WSP>

</div>

is equivalent to

<div>

    ADD  <Wd|WSP>, <Wn|WSP>, #0

</div>

and is the preferred disassembly when `Rd == '11111' || Rn == '11111'`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    MOV  <Xd|SP>, <Xn|SP>

</div>

is equivalent to

<div>

    ADD  <Xd|SP>, <Xn|SP>, #0

</div>

and is the preferred disassembly when `Rd == '11111' || Rn == '11111'`.

###### Assembler Symbols

\<Wd\|WSP\>  
<a href="" id="isa_mov_add_addsub_imm_wdwsp_option">​</a>

Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_mov_add_addsub_imm_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xd\|SP\>  
<a href="" id="isa_mov_add_addsub_imm_xdsp_option">​</a>

Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_mov_add_addsub_imm_xnsp_option__3">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm">ADD (immediate)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-5-ADD--immediate-?lang=en#isa_add_addsub_imm">ADD (immediate)</a> gives the operational information for this instruction.
