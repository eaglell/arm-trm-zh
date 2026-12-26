##### ​D11.3.1 Procedure call and return
instructions

##### D11.3.1 Procedure call and return instructions

<div class="documents-inline-definition-list">

G <sub>PYLXG</sub>  
<div id="pylxg">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> provides means to protect procedure return addresses without recompilation of functions or increasing the code footprint of functions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MXSDP</sub>  
<div id="mxsdp">

On executing any branch with link instruction, before branching to the target address, if the Guarded Control Stack is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack/-D11-2-1-Enabling-the-Guarded-Control-Stack?lang=en#mdterm_gcs_pcr_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack/-D11-2-1-Enabling-the-Guarded-Control-Stack?lang=en#mdterm_gcs_pcr_enabled">PCR Enabled</a> at the current Exception level then a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_push_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_push_operation">procedure return address push operation</a> is generated. The data value for the store operation of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_push_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_push_operation">procedure return address push operation</a> is the value of LR which is created by the branch with link instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MMFFJ</sub>  
<div id="mmffj">

The branch with link instructions are defined as:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-44-BLR?lang=en#isa_blr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-44-BLR?lang=en#isa_blr"><code>BLR</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-45-BLRAA--BLRAAZ--BLRAB--BLRABZ?lang=en#isa_blra" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-45-BLRAA--BLRAAZ--BLRAB--BLRABZ?lang=en#isa_blra"><code>BLRAA, BLRAAZ, BLRAB, BLRABZ</code></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QBJCD</sub>  
<div id="qbjcd">

On executing a procedure return instruction, before branching to the target address, if the Guarded Control Stack at the current Exception level is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack/-D11-2-1-Enabling-the-Guarded-Control-Stack?lang=en#mdterm_gcs_pcr_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack/-D11-2-1-Enabling-the-Guarded-Control-Stack?lang=en#mdterm_gcs_pcr_enabled">PCR Enabled</a>, one of the following operation is generated:

- If the Guarded Control Stack at the current Exception level has <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_return_value_checking_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_return_value_checking_enabled">Return value checking enabled</a>, then a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_compare_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_compare_operation">procedure return address pop and compare operation</a> is generated. The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_compare_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_compare_operation">procedure return address pop and compare operation</a> has a lower priority than any authentication operation performed by the same instruction.

- If the Guarded Control Stack at the current Exception level has <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_return_value_checking_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_return_value_checking_disabled">Return value checking disabled</a>, then a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_operation">procedure return address pop operation</a> is generated. The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_procedure_return_address_pop_operation">procedure return address pop operation</a> has lower priority than any authentication operation performed by the same instruction. The popped value is used as the target address for branching to the next instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MRQPD</sub>  
<div id="mrqpd">

The procedure return instructions are defined as:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-341-RETAA--RETAB?lang=en#isa_reta" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-341-RETAA--RETAB?lang=en#isa_reta"><code>RETAA, RETAB</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-342-RETAASPPC--RETABSPPC?lang=en#isa_retasppc_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-342-RETAASPPC--RETABSPPC?lang=en#isa_retasppc_imm"><code>RETAASPPC, RETABSPPC</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-343-RETAASPPCR--RETABSPPCR?lang=en#isa_retasppcr_reg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-343-RETAASPPCR--RETABSPPCR?lang=en#isa_retasppcr_reg"><code>RETAASPPCR, RETABSPPCR</code></a>.

</div>

</div>
