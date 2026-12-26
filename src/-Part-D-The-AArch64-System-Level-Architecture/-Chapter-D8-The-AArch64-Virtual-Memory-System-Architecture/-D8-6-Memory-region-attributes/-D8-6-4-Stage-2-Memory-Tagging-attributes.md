##### ​D8.6.4 Stage 2 Memory Tagging
attributes

##### D8.6.4 Stage 2 Memory Tagging attributes

<div class="documents-inline-definition-list">

R <sub>KVBTQ</sub>  
<div id="kvbtq">

All statements in this section and subsections require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HKMRJ</sub>  
<div id="hkmrj">

If the stage 1 Tagged attribute is not defined for a memory region then the NoTagAccess attribute is not defined.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FWGDY</sub>  
<div id="fwgdy">

The NoTagAccess attribute is a permission and has no effect on the cacheability of Allocation Tags.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XSYYN</sub>  
<div id="xsyyn">

If all of the following are true, then a stage 2 Permission fault due to the NoTagAccess attribute is generated on a memory access:

- The access is an explicit Allocation Tag read, explicit Allocation Tag write or a Tag Checked access.

- The memory region tagging type for the access is Tagged. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension/-D10-3-Memory-region-tagging-types?lang=en#mdsec_tagged_memory" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D10-The-Memory-Tagging-Extension/-D10-3-Memory-region-tagging-types?lang=en#mdsec_tagged_memory">Memory region tagging types</a>.

- The combined stage 1 and stage 2 memory attributes specify the NoTagAccess attribute.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FYRCG</sub>  
<div id="fyrcg">

A Permission fault due to the NoTagAccess attribute is not generated for a Tag Unchecked memory access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMSKV</sub>  
<div id="ymskv">

On a stage 2 Permission fault due to the NoTagAccess attribute, all of the following are true:

- The fault is taken to EL2.

- The fault is reported as a Data Abort from a lower Exception level.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.TagAccess is 1.

- The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.WnR is set to one of the following:

  - If the fault is due to a Tag write effect, then 1.

  - If the fault is due to a Tag read effect, then 0.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-48-FAR-EL2--Fault-Address-Register--EL2-?lang=en#reg_aarch64_far_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-48-FAR-EL2--Fault-Address-Register--EL2-?lang=en#reg_aarch64_far_el2">FAR_EL2</a> is valid.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PYQZB</sub>  
<div id="pyqzb">

For the purpose of determining whether a Permission fault due to the NoTagAccess attribute is generated for a Tag Checked access, if a Tag Check Fault is configured to have no effect on the PE due to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.{TCF, TCF0}, then the access is treated as Tag Unchecked.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XRKQK</sub>  
<div id="xrkqk">

For more information about the prioritization of a Permission fault due to the NoTagAccess attribute, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_prioritization_of_permission_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_prioritization_of_permission_faults">Prioritization of Permission faults</a>.

</div>

</div>
