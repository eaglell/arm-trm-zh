##### ​C6.2.282 MOV
(wide immediate)

##### C6.2.282 MOV (wide immediate)

Move wide immediate value

This instruction moves a 16-bit immediate value to a register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz">MOVZ</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz">MOVZ</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz">MOVZ</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad7b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad7b" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && hw == '0x')`

<div>

    MOV  <Wd>, #<imm>

</div>

is equivalent to

<div>

    MOVZ  <Wd>, #<imm16>, LSL  #<shift>

</div>

and is the preferred disassembly when `!(IsZero(imm16) && hw != '00')`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    MOV  <Xd>, #<imm>

</div>

is equivalent to

<div>

    MOVZ  <Xd>, #<imm16>, LSL  #<shift>

</div>

and is the preferred disassembly when `!(IsZero(imm16) && hw != '00')`.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_mov_movz_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<imm\>  
<a href="" id="isa_mov_movz_hw_imm16__2">​</a>

For the “32-bit” variant: is a 32-bit immediate which can be encoded in “imm16:hw”.

<a href="" id="isa_mov_movz_hw_imm16__4">​</a>

For the “64-bit” variant: is a 64-bit immediate which can be encoded in “imm16:hw”.

<!-- -->

\<Xd\>  
<a href="" id="isa_mov_movz_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-287-MOVZ?lang=en#isa_movz">MOVZ</a> gives the operational pseudocode for this instruction.
