##### ​C6.2.98
CMPP

##### C6.2.98 CMPP

Compare with tag

This instruction subtracts the 56-bit address held in the second source register from the 56-bit address held in the first source register, updates the condition flags based on the result of the subtraction, and discards the result.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps">SUBPS</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps">SUBPS</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps">SUBPS</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Integer

###### (FEAT_MTE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a197?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a197" />

</div>

###### Encoding

<div>

    CMPP  <Xn|SP>, <Xm|SP>

</div>

is equivalent to

<div>

    SUBPS  XZR, <Xn|SP>, <Xm|SP>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Xn\|SP\>  
<a href="" id="isa_cmpp_subps_xnsp_option__6">​</a>

Is the 64-bit name of the first source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xm\|SP\>  
<a href="" id="isa_cmpp_subps_xmsp_option__2">​</a>

Is the 64-bit name of the second general-purpose source register or stack pointer, encoded in the “Rm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-466-SUBPS?lang=en#isa_subps">SUBPS</a> gives the operational pseudocode for this instruction.
