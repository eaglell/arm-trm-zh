##### ​D8.1.5 Out-of-context translation
regimes

##### D8.1.5 Out-of-context translation regimes

<div class="documents-inline-definition-list">

I <sub>PTDBT</sub>  
<div id="ptdbt">

Software is required to consider the effects on registers and translation tables when a context switch is made from one translation regime to another.

</div>

</div>

###### D8.1.5.1 Speculative memory accesses from out-of-context translation regimes

<div class="documents-inline-definition-list">

R <sub>FKCKH</sub>  
<div id="fkckh">

A PE is not permitted to use the registers or TLB entries associated with an out-of-context translation regime to speculatively access memory or translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NRJPP</sub>  
<div id="nrjpp">

If an implementation is executing at EL3 or EL2, the EL1&0 translation regime is out-of-context.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FCZXS</sub>  
<div id="fczxs">

If an implementation is executing at EL3, the EL2 and EL2&0 translation regimes are out-of-context.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NXZKN</sub>  
<div id="nxzkn">

If an implementation is executing at any Exception level, the EL2, EL2&0, and EL1&0 translation regimes for Security states not selected by the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NS, NSE} are out-of-context.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LFHQG</sub>  
<div id="lfhqg">

When an exception to a higher Exception level occurs, memory accesses caused by the translation table walk for an out-of-context translation regime can continue speculatively after the higher Exception level is entered.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QVPYJ</sub>  
<div id="qvpyj">

When an exception to a higher Exception level occurs, executing a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb">DSB</a> instruction that applies to both loads and stores after entering that higher Exception level ensures that memory accesses caused by a translation table walk for any out-of-context translation regime are completed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GFKHK</sub>  
<div id="gfkhk">

If the *Statistical Profiling Unit* (SPU) is not in use at a lower Exception level, when a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb">DSB</a> instruction is executed and completed after entering a higher Exception level, all of the following apply regarding memory accesses caused by speculative translation table walks from the lower Exception level:

- All of the speculative memory accesses are observed as required by the Shareability and Cacheability attributes of the lower Exception level translation table entries.

- If it is impossible to determine that the speculative memory accesses have been observed by the observers, then these speculative memory accesses can still occur.

- No new memory accesses using the lower Exception level translation table entries occur.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JZRDG</sub>  
<div id="jzrdg">

If the SPU is in use at a lower Exception level, when a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-321-PSB?lang=en#isa_psb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-321-PSB?lang=en#isa_psb">PSB</a> instruction and a subsequent <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb">DSB</a> instruction are executed after entering a higher Exception level, all of the following apply regarding memory accesses caused by speculative translation table walks from a lower Exception level:

- All of the speculative memory accesses are observed as required by the Shareability and Cacheability attributes of the lower Exception level translation table entries.

- If it is impossible to determine that the speculative memory accesses have been observed by the observers, then these speculative memory accesses can still occur.

- No new memory accesses using the lower Exception level translation table entries occur.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MTHPL</sub>  
<div id="mthpl">

For exceptions to the rules in this section when the Trace Buffer Unit is enabled, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-3-Trace-buffer-Self-hosted-mode/-D6-3-1-Behavior-when-address-translation-is-enabled?lang=en#sjfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-3-Trace-buffer-Self-hosted-mode/-D6-3-1-Behavior-when-address-translation-is-enabled?lang=en#sjfrq">R<sub>SJFRQ</sub></a>.

</div>

</div>

###### D8.1.5.2 Register changes when changing virtual machine

<div class="documents-inline-definition-list">

I <sub>XHBRX</sub>  
<div id="xhbrx">

If EL2 is enabled, when a switch from one virtual machine to another occurs, software executing at EL0 or EL1 expects register fields controlling or affecting the EL1&0 regime are modified consistently before the next virtual machine starts execution.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SFZVV</sub>  
<div id="sfzvv">

If the registers fields controlling or affecting the EL1&0 translation regime are modified when changing a virtual machine, then all of the following apply:

- Software executing at EL2 does the modification.

- The registers are modified out-of-context from software executing at EL1 or EL0.

- When modifying the registers, no synchronization precautions are required until the exception return to EL1 or EL0.

</div>

</div>
