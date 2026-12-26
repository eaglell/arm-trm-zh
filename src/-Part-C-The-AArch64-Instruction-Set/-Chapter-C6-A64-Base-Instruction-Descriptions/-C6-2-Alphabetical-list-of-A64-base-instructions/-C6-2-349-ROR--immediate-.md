##### ​C6.2.349 ROR
(immediate)

##### C6.2.349 ROR (immediate)

Rotate right (immediate)

This instruction provides the value of the contents of a register rotated by a variable number of bits. The bits that are rotated off the right end are inserted into the vacated bit positions on the left.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr">EXTR</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr">EXTR</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr">EXTR</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a725?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a725" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0' && imms == '0xxxxx')`

<div>

    ROR  <Wd>, <Ws>, #<shift>

</div>

is equivalent to

<div>

    EXTR  <Wd>, <Ws>, <Ws>, #<shift>

</div>

and is the preferred disassembly when `Rn == Rm`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1' && N == '1')`

<div>

    ROR  <Xd>, <Xs>, #<shift>

</div>

is equivalent to

<div>

    EXTR  <Xd>, <Xs>, <Xs>, #<shift>

</div>

and is the preferred disassembly when `Rn == Rm`.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_ror_extr_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Ws\>  
<a href="" id="isa_ror_extr_rmrn_option">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” and “Rm” fields.

<!-- -->

\<shift\>  
<a href="" id="isa_ror_extr_shift__5">​</a>

For the “32-bit” variant: is the amount by which to rotate, in the range 0 to 31, encoded in the “imms” field.

<a href="" id="isa_ror_extr_shift__6">​</a>

For the “64-bit” variant: is the amount by which to rotate, in the range 0 to 63, encoded in the “imms” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_ror_extr_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_ror_extr_rmrn_option__2">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” and “Rm” fields.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr">EXTR</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-160-EXTR?lang=en#isa_extr">EXTR</a> gives the operational information for this instruction.
