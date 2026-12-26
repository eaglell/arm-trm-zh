##### ​D8.4.4 Effects on instruction execution
permissions and restrictions on instruction fetch

##### D8.4.4 Effects on instruction execution permissions and restrictions on instruction fetch

<div class="documents-inline-definition-list">

I <sub>CSNFS</sub>  
<div id="csnfs">

The descriptors contain fields used to control instruction execution permissions in stage 1 and stage 2 translations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SKGLB</sub>  
<div id="skglb">

If instruction execution is not permitted by one of the following, then the memory region is execute-never:

- Stage 1 Direct permissions are in use, and XN is 1, or both UXN and PXN are 1.

- Stage 1 Indirect permissions are in use and mark the region as execute-never.

- Stage 2 Direct permissions are in use, and XN is 1, or both UXN and PXN are 1.

- Stage 2 Indirect permissions are in use and the Base permissions mark the region as execute-never.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#rsxjg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#rsxjg">R<sub>RSXJG</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#sylgw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#sylgw">R<sub>SYLGW</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFDZQ</sub>  
<div id="bfdzq">

If a memory region is execute-never at the current Exception level, then speculative instruction fetch from that memory region is prohibited.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYKWD</sub>  
<div id="dykwd">

If a memory region is execute-never at the current Exception level, then when an attempt to execute from that memory region occurs, a Permission fault is generated at the first translation stage that determines the region is execute-never.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PTMPK</sub>  
<div id="ptmpk">

If Device memory is not execute-never, then speculative instruction fetch from that memory region is permitted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZZSZZ</sub>  
<div id="zzszz">

For all Exception levels from which a read-sensitive memory region can be accessed, to avoid the possibility of a speculative fetch affecting that memory region, software is expected to define that memory region as execute-never.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WRCYB</sub>  
<div id="wrcyb">

Except for the purposes of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.PAN, the descriptor execute-never fields do not prevent data accesses to the memory region translated by the descriptor.

</div>

</div>

###### D8.4.4.1 Effect of both stage 1 and stage 2 on instruction access permissions

<div class="documents-inline-definition-list">

I <sub>MLMFS</sub>  
<div id="mlmfs">

Both the stage 1 and stage 2 permissions determine the final instruction access permissions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NYXWS</sub>  
<div id="nyxws">

If both stage 1 and stage 2 translations are enabled, then in the absence of other higher-priority <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a>, the instruction execution permissions are combined in one of the following ways:

1.  If instruction execution is not permitted by the stage 1 permissions, then a stage 1 Permission fault is generated, regardless of the stage 2 permissions.

2.  If instruction execution is permitted by the stage 1 permissions, but is not permitted by the stage 2 permissions, then a stage 2 Permission fault is generated.

3.  If instruction execution is permitted by both the stage 1 permissions and the stage 2 permissions, then a Permission fault is not generated.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage">MMU fault prioritization from a single address translation stage</a>.

</div>

</div>

###### D8.4.4.2 Restriction on Secure instruction fetch

<div class="documents-inline-definition-list">

I <sub>SBXWZ</sub>  
<div id="sbxwz">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF bit can be used to prevent instruction execution from Non-secure memory at stage 1 when the PE is executing in Secure state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FNVTF</sub>  
<div id="fnvtf">

If all of the following apply, then an attempt to execute an instruction fetched from memory defined by the stage 1 translation as Non-secure generates a Permission fault:

- The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF is 1.

- Execution is in Secure state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WWBFB</sub>  
<div id="wwbfb">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF bit has no effect on execution in EL3.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZWRVD</sub>  
<div id="zwrvd">

During execution at EL3, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then any attempt to execute an instruction fetched from physical memory other than the Root physical address space causes a Permission fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LNCZM</sub>  
<div id="lnczm">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF does not prevent speculative instruction fetch. If Secure software wants to prevent speculative instruction fetch from a memory region, including Non-secure mappings of that region, then that software needs to define the region as Device, XN.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SQGVJ</sub>  
<div id="sqgvj">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF is permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KYSPD</sub>  
<div id="kyspd">

TLB entries might reflect the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF, therefore any change to the value of that bit requires synchronization and TLB invalidation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JDPXL</sub>  
<div id="jdpxl">

For an implementation that does not implement EL3, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SIF is 0.

</div>

</div>

###### D8.4.4.3 Restriction on Realm instruction fetch

<div class="documents-inline-definition-list">

R <sub>PKTDS</sub>  
<div id="pktds">

If execution is using the Realm EL2 or Realm EL2&0 translation regime, then an attempt to execute an instruction fetched from physical memory other than the Realm PA space generates a stage 1 Permission fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HGXXY</sub>  
<div id="hgxxy">

For the purpose of PAN, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_pan3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_pan3">FEAT_PAN3</a> is implemented, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether a stage 1 translation in the Realm EL2&0 translation regime that resolves to a Non-secure address is treated as Unprivileged execute-never.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMCSL</sub>  
<div id="ymcsl">

If execution is using the Realm EL1&0 translation regime, then any attempt to execute an instruction fetched from physical memory other than the Realm PA space generates a stage 2 Permission fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MQQXW</sub>  
<div id="mqqxw">

If stage 2 translation is disabled in the Realm EL1&0 translation regime, then all OAs are in the Realm PA space and Permission faults due to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-4-Effects-on-instruction-execution-permissions-and-restrictions-on-instruction-fetch?lang=en#ymcsl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-4-Effects-on-instruction-execution-permissions-and-restrictions-on-instruction-fetch?lang=en#ymcsl">R<sub>YMCSL</sub></a> can never occur.

</div>

</div>
