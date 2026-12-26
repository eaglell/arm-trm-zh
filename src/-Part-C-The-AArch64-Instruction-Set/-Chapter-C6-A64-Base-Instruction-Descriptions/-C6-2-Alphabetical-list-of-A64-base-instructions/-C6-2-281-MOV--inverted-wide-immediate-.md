##### ​C6.2.281 MOV
(inverted wide immediate)

##### C6.2.281 MOV (inverted wide immediate)

Move inverted wide immediate value

This instruction moves an inverted 16-bit immediate value to a register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn">MOVN</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn">MOVN</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn">MOVN</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af67?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af67" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && hw == '0x')`

<div>

    MOV  <Wd>, #<imm>

</div>

is equivalent to

<div>

    MOVN  <Wd>, #<imm16>, LSL  #<shift>

</div>

and is the preferred disassembly when `!(IsZero(imm16) && hw != '00') && !IsOnes(imm16)`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    MOV  <Xd>, #<imm>

</div>

is equivalent to

<div>

    MOVN  <Xd>, #<imm16>, LSL  #<shift>

</div>

and is the preferred disassembly when `!(IsZero(imm16) && hw != '00')`.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_mov_movn_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<imm\>  
<a href="" id="isa_mov_movn_hw_imm16">​</a>

For the “32-bit” variant: is a 32-bit immediate, the bitwise inverse of which can be encoded in “imm16:hw”, but excluding `0xFFFF0000` and `0x0000FFFF`.

<a href="" id="isa_mov_movn_hw_imm16__3">​</a>

For the “64-bit” variant: is a 64-bit immediate, the bitwise inverse of which can be encoded in “imm16:hw”.

<!-- -->

\<Xd\>  
<a href="" id="isa_mov_movn_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-286-MOVN?lang=en#isa_movn">MOVN</a> gives the operational pseudocode for this instruction.
