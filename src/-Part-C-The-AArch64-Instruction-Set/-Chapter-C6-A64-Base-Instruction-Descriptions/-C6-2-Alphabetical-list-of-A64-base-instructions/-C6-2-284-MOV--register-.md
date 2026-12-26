##### ​C6.2.284
MOV (register)

##### C6.2.284 MOV (register)

Move register value

This instruction copies the value in a source register to the destination register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift">ORR (shifted register)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift">ORR (shifted register)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift">ORR (shifted register)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac2d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac2d" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    MOV  <Wd>, <Wm>

</div>

is equivalent to

<div>

    ORR  <Wd>, WZR, <Wm>

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    MOV  <Xd>, <Xm>

</div>

is equivalent to

<div>

    ORR  <Xd>, XZR, <Xm>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_mov_orr_log_shift_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_mov_orr_log_shift_wmorwzr__3">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_mov_orr_log_shift_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_mov_orr_log_shift_xmorxzr">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift">ORR (shifted register)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-304-ORR--shifted-register-?lang=en#isa_orr_log_shift">ORR (shifted register)</a> gives the operational information for this instruction.
