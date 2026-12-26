##### ​C6.2.378
SMNEGL

##### C6.2.378 SMNEGL

Signed multiply-negate long

This instruction multiplies two 32-bit register values, negates the product, and writes the result to the 64-bit destination register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl">SMSUBL</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl">SMSUBL</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl">SMSUBL</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d07?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d07" />

</div>

###### Encoding

<div>

    SMNEGL  <Xd>, <Wn>, <Wm>

</div>

is equivalent to

<div>

    SMSUBL  <Xd>, <Wn>, <Wm>, XZR

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_smnegl_smsubl_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_smnegl_smsubl_wnorwzr__5">​</a>

Is the 32-bit name of the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_smnegl_smsubl_wmorwzr__6">​</a>

Is the 32-bit name of the second general-purpose source register holding the multiplier, encoded in the “Rm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl">SMSUBL</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-381-SMSUBL?lang=en#isa_smsubl">SMSUBL</a> gives the operational information for this instruction.
