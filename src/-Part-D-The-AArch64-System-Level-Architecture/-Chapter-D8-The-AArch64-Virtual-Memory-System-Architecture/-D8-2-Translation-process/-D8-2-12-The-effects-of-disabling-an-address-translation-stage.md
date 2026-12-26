##### ​D8.2.12 The effects of disabling an address
translation stage

##### D8.2.12 The effects of disabling an address translation stage

<div class="documents-inline-definition-list">

I <sub>HBZJC</sub>  
<div id="hbzjc">

Stage 1 and stage 2 translations can be disabled independently, and doing so affects the MMU behavior.

</div>

</div>

###### D8.2.12.1 Behavior when stage 1 address translation is disabled

<div class="documents-inline-definition-list">

R <sub>PPDBS</sub>  
<div id="ppdbs">

If stage 1 address translation is disabled, then all of the following apply to memory accesses that would otherwise be translated at stage 1:

- The stage 1 IA is flat mapped to the OA.

- No Translation faults, Access flag faults, or Permission faults can be generated.

- Address size faults and Alignment faults can be generated.

- No memory is guarded.

- The access is to one of the following IPA or PA spaces:

  - For accesses from Non-secure state, the access is to Non-secure IPA or PA space.

  - For accesses from Secure state, the access is to Secure IPA or PA space.

  - For accesses from Realm state, the access is to Realm IPA or PA space.

  - For accesses from Root state, the access is to Root PA space.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DVSPD</sub>  
<div id="dvspd">

If stage 1 translation is disabled, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR(2)_ELx</a> control fields behave as follows:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.{MTX1, MTX0} have their specified behavior.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.{TCMA1, TCMA0} have their specified behavior.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.{TBID1, TBID0} have their specified behavior.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.{TBI1, TBI0} have their specified behavior.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.A1 is used as part of determining the Hardware-defined context for EL0, but has no effect on translation.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.{T1SZ, T0SZ} are used for PAC functionality, but have no effect on translation.

- All other fields have no effect.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WFZPW</sub>  
<div id="wfzpw">

If stage 1 address translation is disabled, then the stage 1 translation assigns one of the following attributes to memory accesses:

- For memory accesses using the EL1&0 regime, if the effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC is 1, then all of the following memory attributes are assigned:

  - The Tagged attribute is set according to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DCT.

  - Normal Inner Write-Back Cacheable Read-Allocate Write-Allocate.

  - Normal Outer Write-Back Cacheable Read-Allocate Write-Allocate.

  - Non-shareable.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, then the XS attribute is set to 0.

- For all other memory accesses, one of the following memory attributes are assigned:

  - For a data access, the Device-nGnRnE memory attribute.

  - For an instruction access, the Normal memory attribute and one of the following:

    - If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.I is 0, then the Non-cacheable and Outer Shareable attributes.

    - If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.I is 1, then the Cacheable, Inner Write-Through Read-Allocate No Write-Allocate, Outer Write-Through Read-Allocate No Write-Allocate Outer Shareable attribute.

  - For data accesses and instruction accesses, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, then the XS attribute is set to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CSDNK</sub>  
<div id="csdnk">

If all of the following apply, then the stage 1 memory attribute assignments and OA can be modified by the stage 2 translation:

- EL1&0 stage 2 address translation is enabled.

- An access using the EL1&0 translation regime occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LBPTY</sub>  
<div id="lbpty">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC is 1, then all of the following apply:

- For all purposes other than reading the value of the bit, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.M is 0, disabling stage 1 address translation in the EL1&0 translation regime.

- If EL2 is enabled, then for all purposes other than reading the value of the bit, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.VM is 1, enabling stage 2 address translation in the EL1&0 translation regime.

</div>

</div>

###### D8.2.12.2 Behavior when stage 2 address translation is disabled

<div class="documents-inline-definition-list">

R <sub>QVLSD</sub>  
<div id="qvlsd">

If stage 2 address translation is disabled, then all of the following apply to memory accesses that would otherwise be translated at stage 2:

- No stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a> can be generated.

- The IPA is flat mapped to the PA.

- The memory attributes and permissions assigned by the stage 1 translation are assigned to the PA.

- The access is to one of the following PA spaces:

  - For accesses from the Non-secure IPA space, the access is to the Non-secure PA space.

  - For accesses from the Secure IPA space, the access is to the Secure PA space.

  - For accesses from the Realm IPA space, the access is to the Realm PA space.

</div>

</div>

###### D8.2.12.3 Instruction fetch behavior when all translation stages are disabled

<div class="documents-inline-definition-list">

I <sub>DLNTB</sub>  
<div id="dlntb">

If all associated address translation stages are disabled, then software is required to place instructions that will be executed in memory regions where those regions and the memory regions immediately following each have all the following properties:

- The memory region size is equal to the minimum implemented translation granule size.

- The memory region is tolerant to speculative accesses.

- The memory region is naturally aligned.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLVZN</sub>  
<div id="wlvzn">

If execution is in AArch64 state and all associated address translation stages are disabled, a memory location might be accessed as a result of an instruction fetch, including a speculative instruction fetch, in all of the following cases:

- The memory location is in the same memory region, or in the next contiguous memory region, as an instruction that simple sequential program execution either requires to be fetched now or has required to be fetched since the last reset.

- The memory location is the target of a direct branch that simple sequential program execution would have taken since the most recent of one of the following:

  - The last reset.

  - The last synchronization of instruction cache maintenance targeting the branch instruction address.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FZQCN</sub>  
<div id="fzqcn">

If all address translation stages are disabled, then speculative instruction fetches can cause unintended memory location accesses, regardless of whether the fetched instruction is committed to execution.

</div>

</div>

###### D8.2.12.4 Effect of disabling address translation on maintenance and address translation instructions

<div class="documents-inline-definition-list">

R <sub>SJBMV</sub>  
<div id="sjbmv">

Cache maintenance instructions act on the target location regardless of all of the following:

- Whether or not any address translation stages are disabled.

- The memory attribute values.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZSSPZ</sub>  
<div id="zsspz">

For an address translation stage that is disabled, cache maintenance instructions use flat address mapping.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FZYGN</sub>  
<div id="fzygn">

If an address translation stage is disabled, TLB maintenance operations are not affected.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HRNPD</sub>  
<div id="hrnpd">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdbfich" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdbfich">A64 Cache maintenance instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-13-Address-translation-instructions?lang=en#mdsec_address_translation_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-13-Address-translation-instructions?lang=en#mdsec_address_translation_instructions">Address translation instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-6-TLB-maintenance-instructions?lang=en#mdsec_tlb_maintenance_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-6-TLB-maintenance-instructions?lang=en#mdsec_tlb_maintenance_instructions">TLB maintenance instructions</a>.

</div>

</div>
