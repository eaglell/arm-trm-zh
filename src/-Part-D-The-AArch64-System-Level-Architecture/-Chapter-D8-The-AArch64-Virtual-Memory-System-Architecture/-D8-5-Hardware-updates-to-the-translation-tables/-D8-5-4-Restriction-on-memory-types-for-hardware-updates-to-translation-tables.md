##### ​D8.5.4 Restriction on memory types for
hardware updates to translation tables

##### D8.5.4 Restriction on memory types for hardware updates to translation tables

<div class="documents-inline-definition-list">

I <sub>YTWWW</sub>  
<div id="ytwww">

A translation table can be placed in Normal memory with any Cacheability.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPRCJ</sub>  
<div id="xprcj">

If hardware update of translation table entries is enabled, software is required to ensure that the translation table is located in memory that supports atomic read-modify-write updates in a coherent manner.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MYHXH</sub>  
<div id="myhxh">

Atomicity properties can only be met at the system level, and some system implementations might not support this functionality in all memory regions, including all of the following:

- Any system memory type that does not support hardware cache coherency.

- Non-cacheable memory, or memory that is treated as Non-cacheable, in an implementation that does not support hardware cache coherency.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PCHYY</sub>  
<div id="pchyy">

The system implementation determines which memory type is treated as Non-cacheable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLTNL</sub>  
<div id="wltnl">

All of the following Conventional memory types architecturally guarantee that hardware updates of the translation tables are atomic:

- Inner Shareable, Inner Write-Back, Outer Write-Back Normal memory.

- Outer Shareable, Inner Write-Back, Outer Write-Back Normal memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NNNMB</sub>  
<div id="nnnmb">

If a translation table hardware update is not atomic as observed by other agents that can access memory, then the update can have one or more of the following effects:

- A synchronous External abort on the translation table walk is generated.

- The instruction generates an SError exception.

- An <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> is generated, reported as an Unsupported atomic hardware update using one of the following Fault status codes:

  - For Data Abort exceptions, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.DFSC = `0b110001`.

  - For Instruction Abort exceptions, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.IFSC = `0b110001`.

  - For an abort on a write to the Statistical Profiling buffer, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-5-PMBSR-EL1--Profiling-Buffer-Status-syndrome-Register--EL1-?lang=en#reg_aarch64_pmbsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-5-PMBSR-EL1--Profiling-Buffer-Status-syndrome-Register--EL1-?lang=en#reg_aarch64_pmbsr_el1">PMBSR_EL1</a>.FSC = `0b110001`.

- The hardware updates occur and all of the following apply:

  - There is no guarantee that the memory accesses are done atomically in regard to accesses to memory by other agents.

  - The instruction might also generate an SError exception.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VSXXT</sub>  
<div id="vsxxt">

If a translation table hardware update is not atomic as observed by other agents that can access memory, and the update generates an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>, all of the following apply:

- If EL2 is implemented and enabled in the current Security state, then for the EL1&0 translation regime, one of the following:

  - If the atomic hardware update is not supported in the stage 1 translation due to the defined memory type, or if the stage 2 translation is not enabled, then this exception is a stage 1 abort and is taken to EL1.

  - In all other cases, the exception is a stage 2 abort and is taken to EL2.

- For a translation stage, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> priority is at an <span class="small">IMPLEMENTATION DEFINED</span> point between all of the following:

  - Immediately before the priority of an Access flag fault that is generated at the same translation stage.

  - Immediately after the priority of a Permission fault that is generated at the same translation stage.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YQMMR</sub>  
<div id="yqmmr">

If translation table hardware updates are not atomic as observed by other agents that can access memory, then in all of the following cases, the architecture permits, but does not require, an address translation instruction to generate an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>, reported as an Unsupported atomic hardware update using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a>.FST = `0b110001`:

- For a stage 1 translation at EL1, stage 1 translation table hardware updates are enabled.

- For EL2 or EL3, translation table hardware updates are enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FGVJW</sub>  
<div id="fgvjw">

For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-6-Possible-implementation-restrictions-on-using-atomic-instructions?lang=en#chdfcdfic4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-2-Atomicity-in-the-Arm-architecture/-B2-2-6-Possible-implementation-restrictions-on-using-atomic-instructions?lang=en#chdfcdfic4">Possible implementation restrictions on using atomic instructions</a>.

</div>

</div>
