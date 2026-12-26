##### ​C6.2.18
APAS

##### C6.2.18 APAS

Associate physical address space

This instruction associates a physical address space with a memory-mapped location that is protected by a memory-side physical address space filter.

For more information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-10-A64-System-instructions-introduced-by-FEAT-RME-GPC3/-C5-10-1-APAS--Associate-PA-space?lang=en#reg_aarch64_apas" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-10-A64-System-instructions-introduced-by-FEAT-RME-GPC3/-C5-10-1-APAS--Associate-PA-space?lang=en#reg_aarch64_apas">APAS, Associate PA space</a>.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### System

###### (FEAT_RME_GPC3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4a8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4a8" />

</div>

###### Encoding

<div>

    APAS  <Xt>

</div>

is equivalent to

<div>

    SYS  #6, C7, C0, #0, <Xt>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Xt\>  
<a href="" id="isa_apas_sys_xtorxzr__3">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rt” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-480-SYS?lang=en#isa_sys">SYS</a> gives the operational pseudocode for this instruction.
