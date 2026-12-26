##### ​C6.2.40
BFXIL

##### C6.2.40 BFXIL

Bitfield extract and insert at low end

This instruction copies a bitfield of `<width>` bits starting from bit position `<lsb>` in the source register to the least significant bits of the destination register, leaving the other destination bits unchanged.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm">BFM</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm">BFM</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm">BFM</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b222?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b222" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0')`

<div>

    BFXIL  <Wd>, <Wn>, #<lsb>, #<width>

</div>

is equivalent to

<div>

    BFM  <Wd>, <Wn>, #<lsb>, #(<lsb>+<width>-1)

</div>

and is the preferred disassembly when `UInt(imms) >= UInt(immr)`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1' && N == '1')`

<div>

    BFXIL  <Xd>, <Xn>, #<lsb>, #<width>

</div>

is equivalent to

<div>

    BFM  <Xd>, <Xn>, #<lsb>, #(<lsb>+<width>-1)

</div>

and is the preferred disassembly when `UInt(imms) >= UInt(immr)`.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_bfxil_bfm_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_bfxil_bfm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<lsb\>  
<a href="" id="isa_bfxil_bfm_lsb__2">​</a>

For the “32-bit” variant: is the bit number of the lsb of the source bitfield, in the range 0 to 31.

<a href="" id="isa_bfxil_bfm_lsb__4">​</a>

For the “64-bit” variant: is the bit number of the lsb of the source bitfield, in the range 0 to 63.

<!-- -->

\<width\>  
<a href="" id="isa_bfxil_bfm_width">​</a>

For the “32-bit” variant: is the width of the bitfield, in the range 1 to 32-\<lsb\>.

<a href="" id="isa_bfxil_bfm_width__2">​</a>

For the “64-bit” variant: is the width of the bitfield, in the range 1 to 64-\<lsb\>.

<!-- -->

\<Xd\>  
<a href="" id="isa_bfxil_bfm_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_bfxil_bfm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm">BFM</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-39-BFM?lang=en#isa_bfm">BFM</a> gives the operational information for this instruction.
