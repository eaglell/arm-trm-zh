##### ​C6.2.487
TRCIT

##### C6.2.487 TRCIT

Trace instrumentation

This instruction generates an instrumentation trace packet that contains the value of the provided register.

For more information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-8-A64-System-instructions-for-the-Trace-Extension/-C5-8-1-TRCIT--Trace-Instrumentation?lang=en#reg_aarch64_trcit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-8-A64-System-instructions-for-the-Trace-Extension/-C5-8-1-TRCIT--Trace-Instrumentation?lang=en#reg_aarch64_trcit">TRCIT, Trace Instrumentation</a>.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### System

###### (FEAT_ITE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898b9?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898b9" />

</div>

###### Encoding

<div>

    TRCIT  <Xt>

</div>

is equivalent to

<div>

    SYS  #3, C7, C2, #7, <Xt>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Xt\>  
<a href="" id="isa_trcit_sys_xtorxzr__3">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rt” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a> gives the operational pseudocode for this instruction.
