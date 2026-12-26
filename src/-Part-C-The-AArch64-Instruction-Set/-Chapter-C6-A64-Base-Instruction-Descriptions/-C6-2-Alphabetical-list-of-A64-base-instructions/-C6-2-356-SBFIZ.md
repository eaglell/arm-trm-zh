##### ​C6.2.356
SBFIZ

##### C6.2.356 SBFIZ

Signed bitfield insert in zeros

This instruction copies a bitfield of `<width>` bits from the least significant bits of the source register to bit position `<lsb>` of the destination register, setting the destination bits below the bitfield to zero, and the bits above the bitfield to a copy of the most significant bit of the bitfield.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm">SBFM</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm">SBFM</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm">SBFM</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a152?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a152" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0' && N == '0')`

<div>

    SBFIZ  <Wd>, <Wn>, #<lsb>, #<width>

</div>

is equivalent to

<div>

    SBFM  <Wd>, <Wn>, #(-<lsb>  MOD  32), #(<width>-1)

</div>

and is the preferred disassembly when `UInt(imms) < UInt(immr)`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1' && N == '1')`

<div>

    SBFIZ  <Xd>, <Xn>, #<lsb>, #<width>

</div>

is equivalent to

<div>

    SBFM  <Xd>, <Xn>, #(-<lsb>  MOD  64), #(<width>-1)

</div>

and is the preferred disassembly when `UInt(imms) < UInt(immr)`.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_sbfiz_sbfm_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_sbfiz_sbfm_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<lsb\>  
<a href="" id="isa_sbfiz_sbfm_lsb">​</a>

For the “32-bit” variant: is the bit number of the lsb of the destination bitfield, in the range 0 to 31.

<a href="" id="isa_sbfiz_sbfm_lsb__3">​</a>

For the “64-bit” variant: is the bit number of the lsb of the destination bitfield, in the range 0 to 63.

<!-- -->

\<width\>  
<a href="" id="isa_sbfiz_sbfm_width">​</a>

For the “32-bit” variant: is the width of the bitfield, in the range 1 to 32-\<lsb\>.

<a href="" id="isa_sbfiz_sbfm_width__2">​</a>

For the “64-bit” variant: is the width of the bitfield, in the range 1 to 64-\<lsb\>.

<!-- -->

\<Xd\>  
<a href="" id="isa_sbfiz_sbfm_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_sbfiz_sbfm_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm">SBFM</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-357-SBFM?lang=en#isa_sbfm">SBFM</a> gives the operational information for this instruction.
