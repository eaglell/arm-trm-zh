##### ​D8.4.3 Effect of both stage 1 and stage 2
on data access permissions

##### D8.4.3 Effect of both stage 1 and stage 2 on data access permissions

<div class="documents-inline-definition-list">

I <sub>QGWYR</sub>  
<div id="qgwyr">

The combination of both the stage 1 and stage 2 permissions determine the final data access permissions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KKXMY</sub>  
<div id="kkxmy">

If both stage 1 and stage 2 translations are enabled, then in the absence of other higher-priority <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a>, the data access permissions are combined in one of the following ways:

1.  If data access to memory is not permitted by the stage 1 permissions, then a stage 1 Permission fault is generated, regardless of the stage 2 permissions.

2.  If data access to memory is permitted by the stage 1 permissions, but is not permitted by the stage 2 permissions, then a stage 2 Permission fault is generated.

3.  If data access to memory is permitted by both the stage 1 permissions and the stage 2 permissions, then a Permission fault is not generated.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage">MMU fault prioritization from a single address translation stage</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JYHLR</sub>  
<div id="jyhlr">

If EL2 is enabled, then all of the following apply to the EL1&0 translation regime:

- For stage 1 translations, all of the following apply:

  - The stage 1 translation is configured and controlled from EL1.

  - Stage 1 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a> are taken to EL1.

- For enabled stage 2 translations, all of the following apply:

  - The stage 2 translation is configured and controlled from EL2.

  - The stage 2 data access permissions do not differentiate between accesses at EL1 or EL0.

  - Software executing at EL2 can assign a write-only permission to a memory region.

  - Stage 2 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU faults</a> are taken to EL2.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BLVHL</sub>  
<div id="blvhl">

Stage 1 Permission faults are reported with a higher priority than stage 2 Permission faults.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FNZDL</sub>  
<div id="fnzdl">

For a virtualization implementation, a hypervisor can define the stage 2 translation permissions to be more restrictive than the stage 1 translation permissions defined by a Guest OS. The final access permissions are the more restrictive of the permissions defined by:

- The Guest OS, in the stage 1 translation tables.

- The hypervisor, in the stage 2 translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SZJGX</sub>  
<div id="szjgx">

The effects of combining access permissions defined by the hypervisor are expected to be functionally transparent to the Guest OS.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SMZSR</sub>  
<div id="smzsr">

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-5-MMU-fault-prioritization-from-a-single-address-translation-stage?lang=en#mdsec_mmu_fault_prioritization_from_a_single_address_translation_stage">MMU fault prioritization from a single address translation stage</a>.

</div>

</div>
