##### ​D1.2.2 The stack pointer registers

##### D1.2.2 The stack pointer registers

<div class="documents-inline-definition-list">

R <sub>BBRKH</sub>  
<div id="bbrkh">

If in AArch64 state, each implemented Exception level has a dedicated stack pointer register. The stack pointer registers are:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-16-SP-EL1--Stack-Pointer--EL1-?lang=en#reg_aarch64_sp_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-16-SP-EL1--Stack-Pointer--EL1-?lang=en#reg_aarch64_sp_el1">SP_EL1</a>.

- If EL2 is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-17-SP-EL2--Stack-Pointer--EL2-?lang=en#reg_aarch64_sp_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-17-SP-EL2--Stack-Pointer--EL2-?lang=en#reg_aarch64_sp_el2">SP_EL2</a>.

- If EL3 is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-18-SP-EL3--Stack-Pointer--EL3-?lang=en#reg_aarch64_sp_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-18-SP-EL3--Stack-Pointer--EL3-?lang=en#reg_aarch64_sp_el3">SP_EL3</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YPMHQ</sub>  
<div id="ypmhq">

When a Warm reset is asserted, the stack pointers are reset to an architecturally <span class="small">UNKNOWN</span> value.

For more information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers?lang=en#aarch64_operations_special_purpose_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers?lang=en#aarch64_operations_special_purpose_registers">Special purpose registers</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_pc_alignment_checking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_pc_alignment_checking">PC alignment checking</a>.

</div>

</div>

###### D1.2.2.1 Stack pointer register selection

<div class="documents-inline-definition-list">

R <sub>CNNQX</sub>  
<div id="cnnqx">

The PE uses the following stack pointers:

- If executing at EL0, then the PE uses the EL0 stack pointer, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a>.

- If executing at EL1, EL2, or EL3, then the PE uses the stack pointer determined by PSTATE.SP:

  - If PSTATE.SP is 0, then the PE uses the EL0 stack pointer, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a>.

  - If PSTATE.SP is 1, then the PE uses the stack pointer for the current Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CSFMY</sub>  
<div id="csfmy">

When an exception is taken, the stack pointer for the target Exception level is selected.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VYNZY</sub>  
<div id="vynzy">

The selected stack pointer can be indicated by a suffix to the Exception level:

- The t suffix, referring to thread, indicates use of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> stack pointer.

- The h suffix, referring to handler, indicates use of the SP_ELx stack pointer.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QZDYD</sub>  
<div id="qzdyd">

The following are the AArch64 stack pointer options:

<div>

| Exception level (EL) | Stack pointer (SP) option                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EL0                  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> |
| EL1                  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-16-SP-EL1--Stack-Pointer--EL1-?lang=en#reg_aarch64_sp_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-16-SP-EL1--Stack-Pointer--EL1-?lang=en#reg_aarch64_sp_el1">SP_EL1</a> |
| EL2                  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-17-SP-EL2--Stack-Pointer--EL2-?lang=en#reg_aarch64_sp_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-17-SP-EL2--Stack-Pointer--EL2-?lang=en#reg_aarch64_sp_el2">SP_EL2</a> |
| EL3                  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-18-SP-EL3--Stack-Pointer--EL3-?lang=en#reg_aarch64_sp_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-18-SP-EL3--Stack-Pointer--EL3-?lang=en#reg_aarch64_sp_el3">SP_EL3</a> |

</div>

</div>

</div>
