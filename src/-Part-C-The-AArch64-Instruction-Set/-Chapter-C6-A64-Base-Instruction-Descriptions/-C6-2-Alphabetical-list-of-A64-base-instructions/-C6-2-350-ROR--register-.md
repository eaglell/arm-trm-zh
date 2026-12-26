##### ​C6.2.350 ROR
(register)

##### C6.2.350 ROR (register)

Rotate right (register)

This instruction provides the value of the contents of a register rotated by a variable number of bits. The bits that are rotated off the right end are inserted into the vacated bit positions on the left. The value of the second source register modulo the register size in bits gives the number of bits by which the first source register is right-shifted.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv">RORV</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv">RORV</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv">RORV</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a539?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a539" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    ROR  <Wd>, <Wn>, <Wm>

</div>

is equivalent to

<div>

    RORV  <Wd>, <Wn>, <Wm>

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    ROR  <Xd>, <Xn>, <Xm>

</div>

is equivalent to

<div>

    RORV  <Xd>, <Xn>, <Xm>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_ror_rorv_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_ror_rorv_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_ror_rorv_wmorwzr__4">​</a>

Is the 32-bit name of the second general-purpose source register holding a shift amount from 0 to 31 in its bottom 5 bits, encoded in the “Rm” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_ror_rorv_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_ror_rorv_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_ror_rorv_xmorxzr__7">​</a>

Is the 64-bit name of the second general-purpose source register holding a shift amount from 0 to 63 in its bottom 6 bits, encoded in the “Rm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv">RORV</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-351-RORV?lang=en#isa_rorv">RORV</a> gives the operational information for this instruction.
