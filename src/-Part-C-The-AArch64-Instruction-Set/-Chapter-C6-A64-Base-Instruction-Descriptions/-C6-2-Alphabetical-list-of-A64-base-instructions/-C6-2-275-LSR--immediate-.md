##### ​C6.2.275 LSR
(immediate)

##### C6.2.275 LSR (immediate)

Logical shift right (immediate)

This instruction shifts a register value right by an immediate number of bits, shifting in zeros, and writes the result to the destination register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm">UBFM</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm">UBFM</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm">UBFM</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ff0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ff0" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0' && imms == '011111')`

<div>

    LSR  <Wd>, <Wn>, #<shift>

</div>

is equivalent to

<div>

    UBFM  <Wd>, <Wn>, #<shift>, #31

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1' && N == '1' && imms == '111111')`

<div>

    LSR  <Xd>, <Xn>, #<shift>

</div>

is equivalent to

<div>

    UBFM  <Xd>, <Xn>, #<shift>, #63

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_lsr_ubfm_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_lsr_ubfm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<shift\>  
<a href="" id="isa_lsr_ubfm_shift">​</a>

For the “32-bit” variant: is the shift amount, in the range 0 to 31, encoded in the “immr” field.

<a href="" id="isa_lsr_ubfm_shift__3">​</a>

For the “64-bit” variant: is the shift amount, in the range 0 to 63, encoded in the “immr” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_lsr_ubfm_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_lsr_ubfm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm">UBFM</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-492-UBFM?lang=en#isa_ubfm">UBFM</a> gives the operational information for this instruction.
