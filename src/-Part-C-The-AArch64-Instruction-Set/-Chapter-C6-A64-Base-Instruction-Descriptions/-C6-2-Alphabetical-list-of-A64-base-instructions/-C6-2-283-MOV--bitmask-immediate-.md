##### ​C6.2.283
MOV (bitmask immediate)

##### C6.2.283 MOV (bitmask immediate)

Move bitmask immediate value

This instruction writes a bitmask immediate value to a register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm">ORR (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm">ORR (immediate)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm">ORR (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a356?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a356" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0')`

<div>

    MOV  <Wd|WSP>, #<imm>

</div>

is equivalent to

<div>

    ORR  <Wd|WSP>, WZR, #<imm>

</div>

and is the preferred disassembly when `!MoveWidePreferred(sf, N, imms, immr)`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    MOV  <Xd|SP>, #<imm>

</div>

is equivalent to

<div>

    ORR  <Xd|SP>, XZR, #<imm>

</div>

and is the preferred disassembly when `!MoveWidePreferred(sf, N, imms, immr)`.

###### Assembler Symbols

\<Wd\|WSP\>  
<a href="" id="isa_mov_orr_log_imm_wdwsp_option">​</a>

Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<imm\>  
<a href="" id="isa_mov_orr_log_imm_imm__bitmask_w2">​</a>

For the “32-bit” variant: is the bitmask immediate, encoded in “imms:immr”, but excluding values which could be encoded by MOVZ or MOVN.

<a href="" id="isa_mov_orr_log_imm_imm__bitmask_x2">​</a>

For the “64-bit” variant: is the bitmask immediate, encoded in “N:imms:immr”, but excluding values which could be encoded by MOVZ or MOVN.

<!-- -->

\<Xd\|SP\>  
<a href="" id="isa_mov_orr_log_imm_xdsp_option">​</a>

Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm">ORR (immediate)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-303-ORR--immediate-?lang=en#isa_orr_log_imm">ORR (immediate)</a> gives the operational information for this instruction.
