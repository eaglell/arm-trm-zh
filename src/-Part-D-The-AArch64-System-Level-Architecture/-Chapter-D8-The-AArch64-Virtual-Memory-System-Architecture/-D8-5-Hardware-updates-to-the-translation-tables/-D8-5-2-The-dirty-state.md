##### ​D8.5.2
The dirty state

##### D8.5.2 The dirty state

<div class="documents-inline-definition-list">

I <sub>HTJWZ</sub>  
<div id="htjwz">

The dirty state is used to indicate a memory block or page has been modified. When hardware update of the dirty state is enabled and Direct permissions are in use, the descriptor DBM field indicates whether the descriptor is a candidate for hardware updates of the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LRMSH</sub>  
<div id="lrmsh">

For the purpose of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs">FEAT_HAFDBS</a> dirty state management, a Block descriptor or Page descriptor can be described as having one of the following states:

- Non-writable.

- Writable-clean.

- Writable-dirty.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XSTDV</sub>  
<div id="xstdv">

If a Block descriptor or Page descriptor is not writable-clean and not writable-dirty, then it is described as *non-writable*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CLBGT</sub>  
<div id="clbgt">

For a translation stage using Indirect permissions, the concept of dirty state exists regardless of whether hardware management of dirty state is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DQQCV</sub>  
<div id="dqqcv">

For a translation stage using Direct permissions with hardware management of the dirty state disabled, the architecture does not have a concept of dirty state. However, a notional dirty state might be managed by software convention.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VRNVZ</sub>  
<div id="vrnvz">

For more information on managing the dirty state in hardware, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state">Hardware management of the dirty state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CPTSY</sub>  
<div id="cptsy">

For a stage 1 translation regime controlled by ELx, hardware management of dirty state is configured by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HD.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZCPYX</sub>  
<div id="zcpyx">

For a stage 2 translation regime, hardware management of dirty state is configured by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HD.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QXCRT</sub>  
<div id="qxcrt">

For stage 1 translations using Indirect permissions that grant write permission, the following table shows the descriptor state based on the Block descriptor and Page descriptor nDirty field:

<div>

| nDirty field | Descriptor state |
|--------------|------------------|
| 0            | Writable-dirty   |
| 1            | Writable-clean   |

</div>

> #### Note
>
> The polarity of the nDirty field matches the polarity of the AP\[2\] field used by Direct permissions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XXBLY</sub>  
<div id="xxbly">

For stage 2 translations using Indirect permissions that grant write permission, the following table shows the descriptor state based on the Block descriptor and Page descriptor Dirty field:

<div>

| Dirty field | Descriptor state |
|-------------|------------------|
| 0           | Writable-clean   |
| 1           | Writable-dirty   |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PPGMC</sub>  
<div id="ppgmc">

For Memory Write Effects whose address is translated by a writable-clean descriptor, if hardware management of dirty state is disabled, then a Permission fault due to dirty state is generated. For information on the priority of a Permission fault due to dirty state, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_prioritization_of_permission_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_prioritization_of_permission_faults">Prioritization of Permission faults</a>.

</div>

</div>

###### D8.5.2.1 Hardware management of the dirty state

<div class="documents-inline-definition-list">

R <sub>QRTKG</sub>  
<div id="qrtkg">

All statements in this section require implementation of the <span class="small">OPTIONAL</span> feature, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs">FEAT_HAFDBS</a>, which supports hardware update of the dirty state. <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs">FEAT_HAFDBS</a> requires <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_haf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_haf">FEAT_HAF</a>, which supports hardware update of the Access flag.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FLYZP</sub>  
<div id="flyzp">

For stage 1 translations, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HD is 1, then dirty state hardware management is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MHJZP</sub>  
<div id="mhjzp">

For stage 2 translations, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HD is 1, then dirty state hardware management is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DLNSK</sub>  
<div id="dlnsk">

If a translation stage uses Direct permissions and hardware update of the dirty state is enabled, then the descriptor DBM field indicates whether the descriptor is a candidate for hardware updates of the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PZFQC</sub>  
<div id="pzfqc">

For translations using Direct permissions, if the DBM field in a Block descriptor or Page descriptor is 0, then all of the following apply:

- For Memory Write Effects whose address is translated by the descriptor, the generation of Permission faults is unaffected by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs">FEAT_HAFDBS</a>.

- Hardware does not update the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XZFQH</sub>  
<div id="xzfqh">

For each translation stage using Direct permissions, if all of the following apply, then a Block descriptor or Page descriptor is described as *writable-clean*:

- Dirty state hardware update is enabled at that translation stage.

- The descriptor DBM field is 1.

- For a descriptor used by stage 1 translation, the AP\[2\] field is 1 and this is the only reason that a Permission fault would be generated due to a write access if dirty state hardware management were disabled.

- For a descriptor used by stage 2 translation, the S2AP\[1\] field is 0 and this is the only reason that a Permission fault would be generated due to a write access if dirty state hardware management were disabled.

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BRFGY</sub>  
<div id="brfgy">

For each translation stage using Direct permissions, if all of the following apply, then a Block descriptor or Page descriptor is described as *writable-dirty*:

- Dirty state hardware update is enabled at that translation stage.

- The descriptor DBM field is 1.

- For a stage 1 translation, the AP\[2\] field is 0.

- For a stage 2 translation, the S2AP\[1\] field is 1.

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HFBCN</sub>  
<div id="hfbcn">

If a translation stage uses Indirect permissions, then dirty state hardware management is not separately determined by each Block descriptor and Page descriptor. This is different from the case where a translation stage uses Direct permissions, and the DBM field indicates whether the descriptor is a candidate for dirty state hardware updates.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BFDYL</sub>  
<div id="bfdyl">

Only if a descriptor is writable-clean, then hardware can update the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TYCNM</sub>  
<div id="tycnm">

For addresses translated by a writable-clean descriptor, if the descriptor dirty state is managed by hardware, then a Permission fault due to dirty state is not generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NSXRD</sub>  
<div id="nsxrd">

For Memory Write Effects whose address is translated by a writable-clean descriptor, if all of the following apply, then hardware updates that descriptor to writable-dirty:

- The descriptor dirty state is managed by hardware.

- The only reason that a Permission fault would be generated due to that Memory Write Effect would be if dirty state hardware management were disabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PQJJR</sub>  
<div id="pqjjr">

For a translation stage, when the dirty state is updated by hardware, the PE updates the corresponding descriptor in memory, in a coherent manner, using an atomic read-modify-write of that descriptor to change the descriptor from writable-clean to writable-dirty.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PRHKD</sub>  
<div id="prhkd">

If the requirements to update both the Access flag and dirty state by hardware are met, the PE is permitted to update the Access flag to 1 as part of the same atomic read-modify-write of the descriptor that performs the dirty state update.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DSHLJ</sub>  
<div id="dshlj">

For a translation stage, Access flag faults are reported with higher priority than Permission faults. Therefore, it is not permitted for hardware to update the dirty state so that a descriptor is writable-dirty but has the Access flag clear.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGJBL</sub>  
<div id="sgjbl">

When the dirty state is updated by hardware, the PE is required to check that any copy of the descriptor cached in a TLB is not stale with regard to the descriptor in memory.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YZSVV</sub>  
<div id="yzsvv">

If the descriptor has changed, then the PE is required to use the new information from the descriptor in memory, regardless of whether the modified descriptor has a different OA, different attributes, or generates a fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WZRPC</sub>  
<div id="wzrpc">

For performance purposes, when the dirty state is updated by hardware, the PE should update or invalidate any TLB entry that contains a previously-cached copy of the descriptor. This is to prevent multiple writes by the PE from causing multiple updates to the descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HQBGN</sub>  
<div id="hqbgn">

Arm expects many implementations to cause a translation table walk to occur when dirty state hardware management causes an update of a translation table descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RNMLQ</sub>  
<div id="rnmlq">

If a Write Effect whose address is translated by a writable-clean descriptor is performed architecturally, then hardware updates the dirty state of that descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYCFD</sub>  
<div id="dycfd">

If a Memory Write Effect whose address is translated by a writable-clean descriptor is not performed architecturally, then unless specified here hardware does not update the dirty state of that descriptor. In all of the following cases, hardware is permitted to update the dirty state while attempting to translate the address of the Memory Write Effect:

- The translation generates an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> that is reported with lower priority than a Permission fault at that translation stage.

- The Memory Write Effect is non-speculative and the translation generates an Alignment fault only arising from the memory type, and the hardware update would have occurred if the Alignment fault was not generated.

- The descriptor is for a stage 1 translation, the Memory Write Effect is non-speculative, and the stage 2 translation of the OA from stage 1 generates a stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>.

- The descriptor is used to translate Memory Write Effects from the Statistical Profiling Buffer. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer?lang=en#chddacca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer?lang=en#chddacca">The Profiling Buffer</a>.

- The final OA from the translation generates a Granule Protection Check fault (GPC fault).

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is implemented and all of the following apply:

  - The descriptor is for a stage 2 translation.

  - The access is non-speculative.

  - The stage 2 translation generates a Permission fault due to the NoTagAccess attribute.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags">FEAT_MTE_CANONICAL_TAGS</a> is implemented and all of the following apply:

  - The descriptor is for a stage 1 translation.

  - The access is non-speculative.

  - The stage 1 translation generates a Permission fault due to a Canonical Tag Check operation.

- The descriptor is used to translate accesses from the Trace Buffer Unit. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-3-Trace-buffer-Self-hosted-mode/-D6-3-4-Accesses-to-the-trace-buffer?lang=en#trace_buffer_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-3-Trace-buffer-Self-hosted-mode/-D6-3-4-Accesses-to-the-trace-buffer?lang=en#trace_buffer_access">Accesses to the trace buffer</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BZXVS</sub>  
<div id="bzxvs">

If a tag write by an instruction that does not also write data is translated by a writable-clean descriptor, but the tag write effect is <span class="small">IGNORED</span> due to one of the following reasons, then if all of the other requirements for a hardware update of Dirty state are met, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether hardware updates the dirty state of that descriptor:

- The stage 1 descriptor does not have the Tagged attribute.

- Allocation Tag Access is disabled for the instruction by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.ATA, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.ATA, or <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.{ATA, ATA0}.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BDJJL</sub>  
<div id="bdjjl">

If both translation stages are enabled, and the conditions to update a stage 1 descriptor by hardware are met, then the stage 2 translation of the location holding that stage 1 descriptor results in one of the following:

- The stage 2 translation grants write permissions and the stage 1 hardware update occurs, including both of the following cases:

  - The stage 2 translation already grants write permission and does not need to be updated.

  - The stage 2 translation is writable-clean and is successfully updated to writable-dirty.

- The stage 2 translation generates a Permission fault due to lack of write access and the stage 1 hardware update does not occur.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TZTHF</sub>  
<div id="tzthf">

If a speculative update of a stage 1 Access flag would otherwise be permitted, but the stage 2 translation of the stage 1 descriptor is read-only, then the speculative update of the stage 1 Access flag does not occur.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JCXVS</sub>  
<div id="jcxvs">

If all of the following apply, hardware can update the dirty state of a stage 2 descriptor even if the stage 1 descriptor is not updated, including the case where the stage 1 descriptor is not a Block descriptor or Page descriptor:

- Stage 1 hardware updates of the Access flag or dirty state are enabled.

- The stage 2 translation of a stage 1 translation table walk uses a writable-clean descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LXCKP</sub>  
<div id="lxckp">

The dirty state hardware update mechanism does not affect the fault reporting priority except in all of the following cases:

- If all of the following stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a> are generated due to a non-speculative access that causes a stage 1 hardware update, then either fault is permitted to be reported:

  - That stage 1 hardware update generates a stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>.

  - The stage 2 translation of the stage 1 OA generates a stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>.

- If a hardware update is permitted, that update is permitted to generate a synchronous External abort or an <span class="small">IMPLEMENTATION DEFINED</span> abort caused by a memory type not supporting an atomic read-modify-write.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QDRWL</sub>  
<div id="qdrwl">

If an instruction that generates more than one single-copy atomic memory access has a fault on some, but not all, of those memory accesses, then all of the following apply:

- All accesses that do not fault are permitted to cause hardware updates of the dirty state.

- For faulting accesses that meet the requirements for hardware updates of the dirty state, those accesses are also permitted to cause hardware updates of the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BSLWF</sub>  
<div id="bslwf">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage">MMU fault prioritization from a single address translation stage</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-3-Faults-and-watchpoints?lang=en#chdghbbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-3-Faults-and-watchpoints?lang=en#chdghbbg">Faults and watchpoints</a>.

</div>

</div>

###### D8.5.2.2 Implications of enabling the dirty state management mechanism

<div class="documents-inline-definition-list">

R <sub>YWCDD</sub>  
<div id="ywcdd">

All statements in this section require implementation of the <span class="small">OPTIONAL</span> feature, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_hafdbs">FEAT_HAFDBS</a>, which supports hardware update of the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TTLCV</sub>  
<div id="ttlcv">

For stage 1 translations, translations using a descriptor in the writable-clean state are considered writable for the purposes of the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.WXN control.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NSYYW</sub>  
<div id="nsyyw">

For stage 1 translations, if the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.WXN is 1, then all of the following apply:

- For a translation regime that supports a single privilege level, translations using a writable-clean descriptor are treated as execute-never.

- For a translation regime that supports two privilege levels, translations using a privileged writable-clean descriptor are treated as privileged execute-never.

- For a translation regime that supports two privilege levels, translations using an unprivileged writable-clean descriptor are treated as unprivileged execute-never.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NKLQN</sub>  
<div id="nklqn">

For a translation regime that supports two privilege levels, translations using an unprivileged writable-clean descriptor are treated as privileged execute-never.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZYGHJ</sub>  
<div id="zyghj">

Cache invalidation instructions and address translation instructions never cause a dirty state hardware update of either:

- The stage 1 Block descriptor or Page descriptor translating the address specified in the instruction.

- The stage 2 Block descriptor or Page descriptor translating the OA from the stage 1 translation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RKMHW</sub>  
<div id="rkmhw">

For cache maintenance and address translation instructions that require write permission, if all of the following apply, then a Permission fault due to dirty state is generated:

- The address specified by the instruction is translated by a writable-clean descriptor.

- The descriptor dirty state is not managed by hardware.

- Indirect permissions are used.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QXXXL</sub>  
<div id="qxxxl">

For all of the following cases, if the stage 1 descriptor is writable-clean, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether hardware updates the dirty state:

- A Store-Exclusive instruction to the memory location fails because the Exclusives monitor is not in the exclusive state.

- A GPC fault is generated on a write to the memory location.

- A synchronous External abort is generated on a write to the memory location.

- A Watchpoint exception is generated on a write to the memory location.

- A synchronous Tag check fault is generated on a write to the memory location.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SJQGP</sub>  
<div id="sjqgp">

For all of the following cases, if the stage 2 descriptor is writable-clean, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether hardware updates the dirty state:

- A Store-Exclusive instruction to the memory location fails because the Exclusives monitor is not in the exclusive state.

- A GPC fault is generated on a write to the memory location.

- A synchronous External abort is generated on a write to the memory location.

- A Watchpoint exception is generated on a write to the memory location.

- A synchronous Tag check fault is generated on a write to the memory location.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KLVVN</sub>  
<div id="klvvn">

A hardware update of the dirty state performed by one PE does not require invalidation of any corresponding TLB entries in other PEs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TXGHB</sub>  
<div id="txghb">

For a `CAS` or `CASP` instruction to an address translated by a writable-clean descriptor, if the comparison fails and the location is therefore not updated, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether hardware updates the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SMTCW</sub>  
<div id="smtcw">

For an `RCW` or `RCWS` instruction to an address translated by a writable-clean descriptor, if the RCW checks or RCWS checks fail and the location is therefore not updated, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether hardware updates the dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KTXCF</sub>  
<div id="ktxcf">

For a stage 2 writable-clean descriptor, if an atomic instruction to the address translated by the descriptor generates a stage 2 Permission fault only as a result of not having read permission, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether hardware updates the dirty state.

</div>

</div>

###### D8.5.2.3 Hardware dirty state tracking structure

<div class="documents-inline-definition-list">

I <sub>NWXLF</sub>  
<div id="nwxlf">

The *hardware dirty state tracking structure* (<span id="cacjaeadg9">HDBSS</span>) keeps a record of dirtied stage 2 Block and Page descriptors, enabling EL2 software to retrieve this information without scanning translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RGTLS</sub>  
<div id="rgtls">

All statements in this section require implementation of the <span class="small">OPTIONAL</span> feature, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hdbss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hdbss">FEAT_HDBSS</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TMYVQ</sub>  
<div id="tmyvq">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is enabled only if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.{HDBSS, HA, HD} are {1, 1, 1}.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GKFDY</sub>  
<div id="gkfdy">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HDBSS is 0, then all of the following apply:

- The PE does not update the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> in response to a dirty state hardware update.

- The PE does not speculatively read the memory region configured by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2">HDBSSBR_EL2</a> fields.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SXBYL</sub>  
<div id="sxbyl">

All of the following apply to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> base address:

- It is a PA configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2">HDBSSBR_EL2</a>.BADDR.

- For encodings of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2">HDBSSBR_EL2</a>.SZ greater than 4KB, bits \[(SZ+12-1):12\] of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2">HDBSSBR_EL2</a>.BADDR are <span class="small">RES0</span>, such that the base address is aligned to its size.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DBTZQ</sub>  
<div id="dbtzq">

The PA space of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> base address is determined by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS}.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JRDPM</sub>  
<div id="jrdpm">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> size is configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-65-HDBSSBR-EL2--Hardware-Dirty-State-Tracking-Structure-Base-Register?lang=en#reg_aarch64_hdbssbr_el2">HDBSSBR_EL2</a>.SZ.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BWVKS</sub>  
<div id="bwvks">

Each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry is eight bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QWSGD</sub>  
<div id="qwsgd">

The following table defines the fields in an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry.

<div>

<table id="tbl_hdbss_tbl">
<caption>Table D8-93 Hardware dirty state tracking structure fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Comment</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>[63:56]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[55:12]</td>
<td>IPA</td>
<td><p>The IPA translated by the stage 2 descriptor that was updated from writable-clean to writable-dirty.</p>
<p>The IPA is aligned to the size of the Page or Block descriptor that was updated.</p>
<p>Bits above the implemented physical address size are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>[11]</td>
<td>NSIPA</td>
<td><p>For Secure state, indicates one of the following:</p>
<ul>
<li><p>0, Secure IPA.</p></li>
<li><p>1, Non-secure IPA.</p></li>
</ul>
<p>For Realm and Non-secure states, this bit is <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>[10:4]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[3:1]</td>
<td>TTWL</td>
<td>Translation table walk level at which the descriptor has been marked dirty. This field is a 3-bit two’s complement signed integer.</td>
</tr>
<tr class="even">
<td>[0]</td>
<td>Valid entry</td>
<td><p>0, entry is invalid.</p>
<p>1, entry is valid.</p></td>
</tr>
</tbody>
</table>

Table D8-93 Hardware dirty state tracking structure fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZKFT</sub>  
<div id="wzkft">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is enabled, then when hardware updates a stage 2 descriptor from writable-clean to writable-dirty, the PE writes to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RYKVL</sub>  
<div id="rykvl">

The index of the next eight-byte <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry to write is indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HKCCN</sub>  
<div id="hkccn">

The PE is permitted to mark <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entries ahead of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX as zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PCTTC</sub>  
<div id="pcttc">

When the PE writes an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry, all the following occur:

- The IPA that caused hardware to update the stage 2 descriptor dirty state, and the associated NSIPA and TTWL, are written to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> using the current <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX. The write is done as a 64-bit single-copy atomic operation.

- The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX is incremented by 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KFLNY</sub>  
<div id="kflny">

Accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> use the same memory attributes as stage 2 translation table walks, including all of the following:

- The endianness configured by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>.EE.

- The Normal memory type.

- The Cacheability and Shareability attributes configured by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.{IRGN0, ORGN0, SH0}.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, accesses are always Tag Unchecked.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec">FEAT_MEC</a> is implemented, the MECID used for stage 2 translation table walks.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_mpam" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_mpam">FEAT_MPAM</a> is implemented, the PARTID value, PMG value, and PARTID space used for stage 2 translation table walks.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NMYYP</sub>  
<div id="nmyyp">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented and GPC is enabled, accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> are subject to Granule Protection Checks.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TCJKB</sub>  
<div id="tcjkb">

If the translation table update or the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> update is observable to the PE that performed the write that caused these updates, then completion of a `DSB` that applies to both loads and stores on the same PE, at an Exception level where EL1&0 is out-of-context, guarantees observability of the other update.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KTVVZ</sub>  
<div id="ktvvz">

If the profiling buffer or trace buffer is enabled, further hardware updates of Dirty state may occur even if the EL1&0 translation regime is out-of-context. Disabling the buffer and executing `PSB CSYNC` or `TSB CSYNC` as appropriate, while the EL1&0 translation regime is out-of-context, before execution of a `DSB` that applies to both loads and stores, is sufficient to guarantee that all updates to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> are observable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>STDKM</sub>  
<div id="stdkm">

If any of the following apply, then there is no guarantee of order between the two updates described, and atomicity and coherency might be lost for the writes:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry and the translation table entry to be updated are at the same location.

- The write to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> and the Memory Write Effect whose address is being translated target the same location.

- The PE writes any <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry, and any other write not performed by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is performed to any location in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> buffer.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CGCHP</sub>  
<div id="cgchp">

On exception entry to ELx, where EL1&0 is out-of-context, outstanding <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> writes performed by the PE during execution at EL1&0 are guaranteed to be observable to Explicit Memory Effects from ELx after completion of a `DSB` instruction that applies to both loads and stores.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XXFYP</sub>  
<div id="xxfyp">

Hardware increments of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX are indirect writes, and are therefore not guaranteed to be observable to direct reads of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a> until completion of a context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RXCMY</sub>  
<div id="rxcmy">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is full when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX is greater than or equal to 2<sup>(HDBSSBR_EL2.SZ+12)</sup>/8.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LMSZL</sub>  
<div id="lmszl">

If an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> access generates an External abort or a GPC fault, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.FSC is updated to a non-zero value, then the update of the FSC field might not happen synchronously relative to some stage 2 hardware updates of the dirty state. Therefore, one or more <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entries might be lost. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacgieabc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacgieabc3">GPC fault on HDBSS access</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cachbdiaf8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cachbdiaf8">External aborts on HDBSS access</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YHLRY</sub>  
<div id="yhlry">

If the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is full and enabled, then the PE does not update any stage 2 descriptors from writable-clean to writable-dirty.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>STJMN</sub>  
<div id="stjmn">

If the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is enabled, and either the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is full or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.FSC is set to any value other than `0b000000`, then all of the following apply:

- The PE cannot append entries to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a>.

- Stage 2 dirty state hardware updates are prevented.

- Any access that requires a stage 2 dirty state hardware update generates a stage 2 Permission fault that is reported as it would be if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HD were 0, and the HDBSSF bit in the appropriate syndrome register is reported as 1. For example:

  - If the fault is reported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.ISS2.HDBSSF is reported as 1, to indicate that the failed update was a result of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> being full or in an error state.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a> is implemented, for a write to the Profiling Buffer, the fault is reported with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#pmbsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#pmbsr_elx">PMBSR_ELx</a>.HDBSSF=1.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> is implemented, for a write to the trace buffer, the fault is reported with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#trbsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#trbsr_elx">TRBSR_ELx</a>.HDBSSF=1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KZMGK</sub>  
<div id="kzmgk">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a> on speculative accesses are never reported.

If the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> is full and enabled, and this generates a stage 2 Permission fault as part of resolving an `AT *E1*` operation executed at EL2, it is reported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-147-PAR-EL1--Physical-Address-Register?lang=en#reg_aarch64_par_el1">PAR_EL1</a> as a stage 2 Permission fault on a stage 1 translation table walk, at the level of stage 2 walk that experienced the fault.

</div>

</div>

**D8.5.2.3.1 GPC fault on HDBSS access**

<div class="documents-inline-definition-list">

R <sub>LHLSD</sub>  
<div id="lhlsd">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented and GPC is enabled, then when the hardware updates the stage 2 descriptor dirty state and the associated <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> access generates a GPC fault, all of the following apply:

- A GPC fault is reported.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX points to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> entry that generated the fault.

- It is <span class="small">IMPLEMENTATION DEFINED</span> which of the following reporting mechanisms is used:

  - An <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> is generated, as though the dirty state hardware update generated the GPC fault, and HDBSSF in the appropriate syndrome register is also set to 1. This is one of:

    - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a> is implemented, and the hardware update of dirty state was for a Profiling Buffer access, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#pmbsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#pmbsr_elx">PMBSR_ELx</a>.HDBSSF.

    - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> is implemented, and the hardware update of dirty state was for a trace buffer access, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#trbsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#trbsr_elx">TRBSR_ELx</a>.HDBSSF.

    - Otherwise, a precise exception is taken, with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.HDBSSF reported as 1.

  - The fault is reported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.FSC.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZRRMT</sub>  
<div id="zrrmt">

For an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> access, if a GPC fault is reported precisely, then that fault can be reported as a Data Abort, Instruction Abort, or Granule Protection Check exception, and taken to EL2 or EL3, according to the criteria described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#chdgibfdf4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#chdgibfdf4">Granule Protection Check faults</a>.

</div>

</div>

**D8.5.2.3.2 External aborts on HDBSS access**

<div class="documents-inline-definition-list">

R <sub>JHHQW</sub>  
<div id="jhhqw">

When an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> write generates an External abort, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.INDEX points to the entry that generated the fault, and it is <span class="small">IMPLEMENTATION DEFINED</span> which of the following reporting mechanisms is used:

- An <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> is generated as though the dirty state hardware update generated the External abort, and this is reported with all of the following properties:

  - For an access generated by the *Statistical Profiling Unit* (SPU) or the *Trace Buffer Unit* (TRBU), the fault is reported as an MMU fault management event. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_spe_exc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_spe_exc">FEAT_SPE_EXC</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_trbe_exc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_trbe_exc">FEAT_TRBE_EXC</a>, as applicable, is implemented, then this might generate an asynchronous Profiling exception.

  - Otherwise, it is reported as a precise Instruction Abort or Data Abort taken to EL2 or EL3, according to the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EA.

  - In all cases, the syndrome register reports both:

    - A synchronous External abort on a translation table walk or translation table hardware update.

    - HDBSSF set to 1, indicating the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> caused a synchronous External abort.

- The fault is reported by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-66-HDBSSPROD-EL2--Hardware-Dirty-State-Tracking-Structure-Producer-Register?lang=en#reg_aarch64_hdbssprod_el2">HDBSSPROD_EL2</a>.FSC.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MWNLK</sub>  
<div id="mwnlk">

When an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a> write generates a synchronous External abort, the MMU is permitted to do a hardware update of the stage 2 dirty state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QNJKV</sub>  
<div id="qnjkv">

When the hardware update of the stage 2 dirty state generates a synchronous External abort, or an Unsupported atomic hardware update fault, the MMU is permitted to write to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a>.

</div>

</div>

###### D8.5.2.4 Hardware accelerator for cleaning dirty state

<div class="documents-inline-definition-list">

I <sub>DRTDK</sub>  
<div id="drtdk">

The *hardware accelerator for cleaning dirty state* (<span id="cacjiadbh5">HACDBS</span>) accelerates the process of updating Block and Page descriptors from writable-dirty to writable-clean.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QLGSL</sub>  
<div id="qlgsl">

All statements in this section require implementation of the <span class="small">OPTIONAL</span> feature, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hacdbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_hacdbs">FEAT_HACDBS</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CYLPL</sub>  
<div id="cylpl">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> is an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjaeadg9">HDBSS</a>-like structure originating from either the same PE or different PEs. The format of entries in this structure is described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#tbl_hdbss_tbl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#tbl_hdbss_tbl">Table D8-93</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGSDY</sub>  
<div id="bgsdy">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> processing is enabled only if all of the following apply:

- The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.EN is 1.

- The programmed value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.VM is 1.

- Execution is at EL2 or lower Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BBWCH</sub>  
<div id="bbwch">

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> processing is disabled by a changing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.EN from 1 to 0, or because of exception entry to EL3, completion of a `DSB` instruction that applies to both loads and stores guarantees that all outstanding HACDBS reads and translation table walks have completed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BYRXM</sub>  
<div id="byrxm">

All of the following apply to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> base address:

- It is a PA configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.BADDR.

- For encodings of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.SZ greater than 4KB, bits \[(SZ+12-1):12\] of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.BADDR are <span class="small">RES0</span>, such that the base address is aligned to its size.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HGVVT</sub>  
<div id="hgvvt">

The PA space of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> base address is determined by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS}.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TQKLR</sub>  
<div id="tqklr">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> size is configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.SZ.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VRMKP</sub>  
<div id="vrmkp">

Each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry is eight bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SNFDZ</sub>  
<div id="snfdz">

When processing an entry in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>, all of the following apply:

- The PE reads the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry at the current value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX. The read is done as a 64-bit single-copy atomic operation.

- If the entry is valid, the PE decodes the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry to determine the IPA, NSIPA and TTWL fields.

- For a valid entry, the PE uses a stage 2 translation table walk to locate the stage 2 Block or Page descriptor that translates the IPA, and NSIPA attribute if appropriate. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-1-Translation-table-walk?lang=en#mdsec_translation_table_walk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-1-Translation-table-walk?lang=en#mdsec_translation_table_walk">Translation table walk</a>.

- If any fault is generated, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> processing stops and the fault reporting requirements apply.

- If no fault is generated, then all of the following apply:

  - If the stage 2 descriptor is writable-dirty, then that descriptor is updated to writable-clean in a coherent manner, using an atomic read-modify-write.

  - If the stage 2 descriptor is writable-clean, it is not updated.

  - The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX is incremented by 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KTPXV</sub>  
<div id="ktpxv">

For the purpose of processing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entries and qualifying a descriptor as writable-clean or writable-dirty in this context, it is not required that stage 2 dirty state hardware update be enabled.

If stage 2 Direct permissions are used, then the descriptor DBM bit must be 1 for the descriptor to be considered writable-dirty.

If stage 2 Indirect permissions are used, then the descriptor is writable-dirty if the Dirty bit in the descriptor is 1, and the permissions configured for the descriptor include Data Write or MMU Write permission.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZLNFF</sub>  
<div id="zlnff">

If an entry in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> is not valid, then all of the following apply:

- The PE does not process the invalid entry.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX is incremented by 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XZGCW</sub>  
<div id="xzgcw">

When the PE processes an entry and updates the corresponding stage 2 descriptor to writable-clean, the PE is not required to update any copy of that descriptor cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFTGZ</sub>  
<div id="bftgz">

Accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> use the same memory attributes as stage 2 translation table walks, including all of the following:

- The endianness configured by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>.EE.

- The Normal memory type.

- The Cacheability and Shareability attributes configured by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.{IRGN0, ORGN0, SH0}.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, accesses are always Tag Unchecked.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec">FEAT_MEC</a> is implemented, the MECID used for stage 2 translation table walks.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_mpam" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_mpam">FEAT_MPAM</a> is implemented, the PARTID value, PMG value, and PARTID space used for stage 2 translation table walks.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PQQJG</sub>  
<div id="pqqjg">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented and GPC is enabled, accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> are subject to Granule Protection Checks.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDFSP</sub>  
<div id="tdfsp">

For the purpose of cleaning <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entries, Overlay permissions and the AssuredOnly property are ignored.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JSHZF</sub>  
<div id="jshzf">

If the requirements in this subsection and the requirements for fault reporting are met, then the PE is permitted to process entries in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> ahead of the current value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HWNDK</sub>  
<div id="hwndk">

In the absence of an error, all entries preceding the entry pointed to by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX have been successfully cleaned.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DPCSW</sub>  
<div id="dpcsw">

In the presence of an error, all the entries preceding the entry pointed to by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX have been successfully cleaned and the entry at the current index caused a fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WWTCD</sub>  
<div id="wwtcd">

In the presence of an error, the PE is permitted to have successfully cleaned entries after the one pointed to by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RMLQL</sub>  
<div id="rmlql">

If the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> has empty entries, software can cause the PE to terminate processing before the end of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> is reached. This is done by programming the first empty entry in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> as follows:

- The Valid field is set to 1.

- The TTWL field is set to a reserved value.

- The remaining fields are set to any value.

Processing this entry causes the PE to raise an error, at which point software can intervene and disable processing of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LFZLR</sub>  
<div id="lfzlr">

Hardware has finished processing the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX is greater than or equal to 2<sup>(HACDBSBR_EL2.SZ+12)</sup>/8.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DLWRN</sub>  
<div id="dlwrn">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> interrupt request signal, `HACDBSIRQ`, is a level-sensitive interrupt request that is asserted when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.EN is 1, and one or more of the following are true:

- Hardware has finished processing the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON is set to a value other than `0b00`.

The interrupt remains asserted until both conditions are no longer true.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RMVBG</sub>  
<div id="rmvbg">

If a *Generic Interrupt Controller* (GIC) is implemented, `HACDBSIRQ` must be a *Private Peripheral Interrupt* (PPI) in a multiprocessor system. This interrupt is signaled by the PE that implements the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GQLDJ</sub>  
<div id="gqldj">

When hardware has finished processing the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>, all of the following occur:

- The PE stops processing entries from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>.

- The `HACDBSIRQ` is asserted.

> #### Note
>
> When the PE stops processing the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>, it is the responsibility of EL2 software to set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.EN to 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MRBXC</sub>  
<div id="mrbxc">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.EN is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a> does not indicate any error state, and software modifies <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-57-HACDBSBR-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Base-Register?lang=en#reg_aarch64_hacdbsbr_el2">HACDBSBR_EL2</a>.{BADDR, SZ} or any field in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>, then any of the following are permitted to occur:

- The direct write is <span class="small">IGNORED</span>.

- The fields in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a> become <span class="small">UNKNOWN</span>.

- The address used for fetches of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entries is <span class="small">UNKNOWN</span>.

</div>

</div>

**D8.5.2.4.1 HACDBS errors**

<div class="documents-inline-definition-list">

I <sub>YFJTM</sub>  
<div id="yfjtm">

When an error occurs while processing an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON indicates the reason for the error.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZJYKS</sub>  
<div id="zjyks">

When reading an entry from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> generates any of the following, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON is set to `0b01`:

- An External abort.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then a GPC fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LMZLD</sub>  
<div id="lmzld">

When an entry from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> is processed and the translation table walk for the IPA generates an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a> at any lookup level, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON is set to `0b10`. This includes all <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a> except for the following:

- If the Access flag in the Block or Page descriptor is 0, an Access flag fault is not generated and the PE can update the descriptor to writable-clean.

- A Permission fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HDDCT</sub>  
<div id="hddct">

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry is processed and any of the following apply during the translation table walk for the IPA, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON is set to `0b11`:

- The write permissions provided by the descriptor are anything other than writable-clean or writable-dirty.

- The Contiguous bit in the Block or Page descriptor is 1.

- The final lookup level does not match the TTWL field in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FQSJP</sub>  
<div id="fqsjp">

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON is set to a value other than `0b00`, all of the following occur:

- The PE stops processing entries from the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>.

- `HACDBSIRQ` is asserted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WHMDV</sub>  
<div id="whmdv">

When a fault is generated, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX points to either:

- In the presence of a single fault, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry that generated the fault.

- In the presence of multiple faults, the oldest <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry that generated a fault. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX is the smallest value pointing to an entry that generated a fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LYJMC</sub>  
<div id="lyjmc">

Arm expects that after resolving an error related to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a>, EL2 software increments <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.INDEX by 1 and sets <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-58-HACDBSCONS-EL2--Hardware-Accelerator-for-Cleaning-Dirty-State-Consumer-Register?lang=en#reg_aarch64_hacdbscons_el2">HACDBSCONS_EL2</a>.ERR_REASON to `0b00`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLNPL</sub>  
<div id="wlnpl">

When an error occurs while processing an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entry, subsequent completion of a `DSB` instruction that applies to both loads and stores on the same PE guarantees that all outstanding fetches of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entries, and stage 2 translation table walks for processing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#cacjiadbh5">HACDBS</a> entries, have completed.

</div>

</div>
