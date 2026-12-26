##### ​H2.4.3 Decode tables

##### H2.4.3 Decode tables

The syntax in the decode tables is defined as follows:

1  
The bit has a fixed value of 1.

0  
The bit has a fixed value of 0.

!=  
The field has any value other than the value or values specified. The field might be an encoding field in the instruction whose value is supplied by the debugger.

> #### Note
>
> The instruction encodings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base">A64 Base Instruction Descriptions</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions?lang=en#autogen_instructions_t32_a32_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions?lang=en#autogen_instructions_t32_a32_base">T32 and A32 Base Instruction Set Instruction Descriptions</a> might show these bits as (0) or (1). A debugger must set these bits to 0 or 1, as appropriate.

Any other value indicates an encoding field in the instruction whose value is supplied by the debugger. Some values might be reserved or <span class="small">UNDEFINED</span>, in which case the instruction is <span class="small">UNDEFINED</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state, as it is in Non-debug state.

For more information about the instruction encodings, see:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base">A64 Base Instruction Descriptions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions?lang=en#autogen_instructions_t32_a32_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions?lang=en#autogen_instructions_t32_a32_base">T32 and A32 Base Instruction Set Instruction Descriptions</a>.

For information about the syntax used in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_caciicca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_caciicca">Figure H2-1</a>, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdgcgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdgcgi">Figure H2-2</a>, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_caccaehc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_caccaehc">Figure H2-3</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdecjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdecjb">Figure H2-4</a>, see:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-2-Structure-of-the-A64-assembler-language/-C1-2-2-Common-syntax-terms?lang=en#chdcieeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-2-Structure-of-the-A64-assembler-language/-C1-2-2-Common-syntax-terms?lang=en#chdcieeh">Common syntax terms</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-4-Assembler-symbols?lang=en#babjichb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-4-Assembler-symbols?lang=en#babjichb">Assembler symbols</a>.

###### H2.4.3.1 A64 instructions that are modified in Debug state

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_caciicca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_caciicca">Figure H2-1</a> shows the A64 instructions that are modified in Debug state. For information of how these are packed in the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-32-EDITR--External-Debug-Instruction-Transfer-Register?lang=en#reg_ext_editr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-32-EDITR--External-Debug-Instruction-Transfer-Register?lang=en#reg_ext_editr">EDITR</a>, see the register description.

<div id="fig_caciicca" class="documents-fignone">

<div>

<span class="documents-figcap">Figure H2-1 Modified A64 instructions in Debug state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89aa1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89aa1" alt="Modified A64 instructions in Debug state" />

</div>

###### H2.4.3.2 T32 instructions that are modified in Debug state

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdgcgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdgcgi">Figure H2-2</a> shows the T32 instructions that are modified in Debug state, with the first halfword on the left side and the second halfword on the right side. For information of how these are packed in the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-32-EDITR--External-Debug-Instruction-Transfer-Register?lang=en#reg_ext_editr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-32-EDITR--External-Debug-Instruction-Transfer-Register?lang=en#reg_ext_editr">EDITR</a>, see the register description.

<div id="fig_cacdgcgi" class="documents-fignone">

<div>

<span class="documents-figcap">Figure H2-2 Modified T32 instructions in Debug state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af50?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af50" alt="Modified T32 instructions in Debug state" />

</div>

###### H2.4.3.3 A64 instructions that are unchanged in Debug state

This section shows the A64 instructions that are unchanged in Debug state, other than some unallocated and <span class="small">UNDEFINED</span> instructions.

<div id="fig_caccaehc" class="documents-fignone">

<div>

<span class="documents-figcap">Figure H2-3</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b30?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b30" />

</div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5b4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5b4" />

</div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89817?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89817" />

</div>

###### H2.4.3.4 T32 instructions that are unchanged in Debug state

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdecjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-3-Decode-tables?lang=en#fig_cacdecjb">Figure H2-4</a> shows the T32 instructions that are unchanged in Debug state, other than some unallocated and <span class="small">UNDEFINED</span> instructions. It shows the T32 instructions with the first halfword on the left side and the second halfword on the right side.

<div id="fig_cacdecjb" class="documents-fignone">

<div>

<span class="documents-figcap">Figure H2-4 T32 instructions that are unchanged in Debug state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a26c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a26c" alt="T32 instructions that are unchanged in Debug state" />

</div>
