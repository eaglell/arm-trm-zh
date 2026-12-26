##### ​D8.3.1
VMSAv8-64 descriptor formats

##### D8.3.1 VMSAv8-64 descriptor formats

###### D8.3.1.1 VMSAv8-64 Table descriptor format

<div class="documents-inline-definition-list">

R <sub>PGHRP</sub>  
<div id="pghrp">

Throughout this section, if an address translation stage is not specified, then references to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS also apply to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TWKLX</sub>  
<div id="twklx">

The following figure shows all of following stage 1 and stage 2 VMSAv8-64 Table descriptor formats:

- 4KB, 16KB, and 64KB granules using a 48-bit next-level table address.

- If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1, the 4KB and 16KB granules using a 52-bit next-level table address.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented, the 64KB granule using a 52-bit next-level table address.

<div id="fig_mdfig_tabledescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-12 VMSAv8-64 Table descriptor formats</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adac?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adac" alt="VMSAv8-64 Table descriptor formats" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LZSBS</sub>  
<div id="lzsbs">

For a stage 1 translation, the following figure shows the next-level attribute fields in a VMSAv8-64 Table descriptor.

For a stage 2 translation, all of the following apply:

- Bit\[63\] is <span class="small">RES0</span>.

- Bits\[62:59\] are one of the following:

  - If stage 2 Indirect permissions are disabled, then <span class="small">RES0</span>.

  - If stage 2 Indirect permissions are enabled, then <span class="small">IGNORED</span>.

- Bits\[58:51\] are <span class="small">IGNORED</span>.

<!-- -->

<div id="fig_mdfig_tabledescriptorstage1attr" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-13 Stage 1 next-level attribute fields in a VMSAv8-64 Table descriptor</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b364?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b364" alt="Stage 1 next-level attribute fields in a VMSAv8-64 Table descriptor" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YWCCT</sub>  
<div id="ywcct">

For stage 1 translations, the following table defines the fields in the VMSAv8-64 Table descriptor. In this table, NLTA is the next level table address.

<div>

<table id="tbl_mdtbl_stage_1_table_descriptor_fields">
<caption>Table D8-50 Stage 1 VMSAv8-64 Table descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">[63]</td>
<td><span class="small">RES0</span></td>
<td>The Security state is not Secure state.</td>
</tr>
<tr class="even">
<td>NSTable</td>
<td><p>Secure state.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_hierarchical_control_of_secure_or_non_secure_memory_accesses" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_hierarchical_control_of_secure_or_non_secure_memory_accesses">Hierarchical control of Secure or Non-secure memory accesses</a>.</p></td>
</tr>
<tr class="odd">
<td>[62:61]</td>
<td>APTable[1:0]</td>
<td><p>Hierarchical permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_data_access_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_data_access_permissions">Hierarchical control of data access Direct permissions</a>.</p>
<p>For EL1&amp;0 translations, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV, NV1} is {1, 1}, then APTable[0] is treated as 0 regardless of the actual value.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1">Additional behavior when HCR_EL2.NV is 1 and HCR_EL2.NV1 is 1</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="3">[60]</td>
<td>XNTable</td>
<td><p>Hierarchical permissions are enabled and the translation regime supports a single privilege level.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions">Hierarchical control of instruction execution for Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>UXNTable</td>
<td><p>Hierarchical permissions are enabled and the translation regime supports two privilege levels.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions">Hierarchical control of instruction execution for Direct permissions</a>.</p></td>
</tr>
<tr class="even">
<td>PXNTable</td>
<td><p>Hierarchical permissions are enabled, the EL1&amp;0 translation regime, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV, NV1} is {1, 1}.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions">Hierarchical control of instruction execution for Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[59]</td>
<td><span class="small">RES0</span></td>
<td><p>Hierarchical permissions are enabled and one of the following applies:</p>
<ul>
<li><p>The translation regime supports a single privilege level.</p></li>
<li><p>The EL1&amp;0 translation regime and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV, NV1} is {1, 1}.</p></li>
</ul>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1">Additional behavior when HCR_EL2.NV is 1 and HCR_EL2.NV1 is 1</a>.</p></td>
</tr>
<tr class="even">
<td>PXNTable</td>
<td><p>Hierarchical permissions are enabled and the translation regime supports two privilege levels.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_hierarchical_control_of_instruction_execution_permissions">Hierarchical control of instruction execution for Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>[58:53]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[52]</td>
<td><span class="small">IGNORED</span></td>
<td>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch">PnCH</a> is 0.</td>
</tr>
<tr class="odd">
<td></td>
<td>Protected</td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch">PnCH</a> is 1.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute">Stage 1 Protected Attribute</a>.</p></td>
</tr>
<tr class="even">
<td>[51]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[50]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[49:48]</td>
<td><span class="small">RES0</span></td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 0, or the 64KB translation granule is used.</td>
</tr>
<tr class="odd">
<td>NLTA[49:48]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1.</td>
</tr>
<tr class="even">
<td rowspan="4">[47:12]</td>
<td>NLTA[47:12]</td>
<td>The 4KB translation granule is used.</td>
</tr>
<tr class="odd">
<td>NLTA[47:14]</td>
<td><p>The 16KB translation granule is used.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>NLTA[47:16]</td>
<td><p>The 64KB translation granule is used and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is not implemented.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td><p>NLTA[47:16]:</p>
<p>NLTA[51:48]</p></td>
<td>The 64KB translation granule is used and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented.</td>
</tr>
<tr class="even">
<td>[11]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2">[10]</td>
<td><span class="small">IGNORED</span></td>
<td>Hardware managed Table descriptor Access flag is not enabled.</td>
</tr>
<tr class="even">
<td>Access flag (AF)</td>
<td><p>Hardware managed Table descriptor Access flag is enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5">Hardware management of the Table descriptor Access Flag</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[9:8]</td>
<td><span class="small">IGNORED</span></td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 0, or the 64KB translation granule is used.</td>
</tr>
<tr class="even">
<td>NLTA[51:50]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1.</td>
</tr>
<tr class="odd">
<td>[7:2]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[1]</td>
<td>Table descriptor</td>
<td>1, for lookup levels less than lookup level 3.</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-50 Stage 1 VMSAv8-64 Table descriptor fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LPCPS</sub>  
<div id="lpcps">

For stage 1 translations in the EL3 translation regime, the removal of NSTable in Root state is a change from the behavior of EL3 in Secure state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFNBW</sub>  
<div id="xfnbw">

For stage 2 translations, the following table defines the fields in the VMSAv8-64 Table descriptor. In this table, NLTA is the next level table address.

<div>

<table id="tbl_mdtbl_stage_2_table_descriptor_fields">
<caption>Table D8-51 Stage 2 VMSAv8-64 Table descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>[63]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[62:59]</td>
<td><span class="small">RES0</span></td>
<td>Stage 2 Indirect permissions are disabled.</td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td><p>Stage 2 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions">Stage 2 Indirect permissions</a>.</p></td>
</tr>
<tr class="even">
<td>[58:51]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[50]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[49:48]</td>
<td><span class="small">RES0</span></td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 0, or the 64KB translation granule is used.</td>
</tr>
<tr class="odd">
<td>NLTA[49:48]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1.</td>
</tr>
<tr class="even">
<td rowspan="4">[47:12]</td>
<td>NLTA[47:12]</td>
<td>The 4KB translation granule is used.</td>
</tr>
<tr class="odd">
<td>NLTA[47:14]</td>
<td><p>The 16KB translation granule is used.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>NLTA[47:16]</td>
<td><p>The 64KB translation granule is used and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is not implemented.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td><p>NLTA[47:16]:</p>
<p>NLTA[51:48]</p></td>
<td>The 64KB translation granule is used and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented.</td>
</tr>
<tr class="even">
<td>[11]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2">[10]</td>
<td><span class="small">IGNORED</span></td>
<td>Hardware managed Table descriptor Access flag is not enabled.</td>
</tr>
<tr class="even">
<td>Access flag (AF)</td>
<td><p>Hardware managed Table descriptor Access flag is enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5">Hardware management of the Table descriptor Access Flag</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[9:8]</td>
<td><span class="small">IGNORED</span></td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 0, or the 64KB translation granule is used.</td>
</tr>
<tr class="even">
<td>NLTA[51:50]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1.</td>
</tr>
<tr class="odd">
<td>[7:2]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[1]</td>
<td>Table descriptor</td>
<td>1, for lookup levels less than lookup level 3.</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-51 Stage 2 VMSAv8-64 Table descriptor fields

</div>

</div>

</div>

###### D8.3.1.2 VMSAv8-64 Block descriptor and Page descriptor formats

<div class="documents-inline-definition-list">

R <sub>WLDSK</sub>  
<div id="wldsk">

Throughout this section, if an address translation stage is not specified, then references to the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS also apply to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GBPDK</sub>  
<div id="gbpdk">

The following figure shows all of the following VMSAv8-64 Block descriptor formats:

- 4KB, 16KB, and 64KB granules using a 48-bit OA.

- If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1, the 4KB and 16KB granules using a 52-bit OA.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is supported, the 64KB granule using a 52-bit OA.

<div id="fig_mdfig_blockdescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-14 VMSAv8-64 Block descriptor formats</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2b2?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2b2" alt="VMSAv8-64 Block descriptor formats" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WNCLB</sub>  
<div id="wnclb">

The following figure shows all of the following VMSAv8-64 Page descriptor formats:

- 4KB, 16KB, and 64KB granules using a 48-bit OA.

- If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1, the 4KB and 16KB granules using a 52-bit OA.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is supported, the 64KB granule using a 52-bit OA.

<div id="fig_mdfig_pagedescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-15 VMSAv8-64 Page descriptor formats</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1ef?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1ef" alt="VMSAv8-64 Page descriptor formats" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GLMLD</sub>  
<div id="glmld">

For a stage 1 translation, the following figure shows the attribute fields in VMSAv8-64 Block descriptors and Page descriptors, split into upper attributes and lower attributes.

<div id="fig_mdfig_bpdescriptorstage1attr" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-16 Stage 1 attribute fields in VMSAv8-64 Block and Page descriptors</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0b3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0b3" alt="Stage 1 attribute fields in VMSAv8-64 Block and Page descriptors" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JJNHR</sub>  
<div id="jjnhr">

For stage 1 translations, the following table defines the fields in the VMSAv8-64 Block and Page descriptors. In this table, OAB is the OA base that is appended to the IA supplied to the translation stage to produce the final OA supplied by the translation stage.

<div>

<table id="tbl_mdtbl_stage_1_block_page_descriptor_fields">
<caption>Table D8-52 Stage 1 VMSAv8-64 Block and Page descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="4">[63]</td>
<td><span class="small">IGNORED</span></td>
<td>Secure state.</td>
</tr>
<tr class="even">
<td>Reserved for software use</td>
<td>Non-secure state, or the Realm EL1&amp;0 translation regime.</td>
</tr>
<tr class="odd">
<td>Alternate MECID (AMEC)</td>
<td><p>Realm EL2 or Realm EL2&amp;0 translation regimes, and the descriptor NS field is 0.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-12-Memory-Encryption-Contexts-extension?lang=en#mdsec_mec_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-12-Memory-Encryption-Contexts-extension?lang=en#mdsec_mec_extension">Memory Encryption Contexts extension</a>.</p></td>
</tr>
<tr class="even">
<td><span class="small">RES0</span></td>
<td>Realm EL2 or Realm EL2&amp;0 translation regimes, and the descriptor NS field is 1.</td>
</tr>
<tr class="odd">
<td rowspan="3">[62:60]</td>
<td><span class="small">IGNORED</span></td>
<td><p>Both of the following apply:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is not implemented or PBHA is not enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p></li>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_s1poe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_s1poe">FEAT_S1POE</a> is not implemented or stage 1 Overlay permissions are not enabled.</p></li>
</ul></td>
</tr>
<tr class="even">
<td>PBHA[3:1]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is implemented and the PBHA bit is enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes">Page Based Hardware attributes</a>.</p></td>
</tr>
<tr class="odd">
<td>POIndex[2:0]</td>
<td><p>Stage 1 Overlay permissions enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_overlay_permissions">Stage 1 Overlay permissions</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="3">[59]</td>
<td><span class="small">IGNORED</span></td>
<td><p>Both of the following apply:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is not implemented or PBHA is not enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p></li>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie">FEAT_AIE</a> is not implemented or the stage 1 Attribute Index Extension is not enabled.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td>PBHA[0]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is implemented and the PBHA bit is enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes">Page Based Hardware attributes</a>.</p></td>
</tr>
<tr class="even">
<td>AttrIndx[3]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie">FEAT_AIE</a> is enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes">Stage 1 memory type and Cacheability attributes</a>.</p></td>
</tr>
<tr class="odd">
<td>[58:55]</td>
<td>Reserved for software use</td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="4">[54]</td>
<td>Execute-never (XN)</td>
<td><p>The translation regime supports a single privilege level.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions">Stage 1 instruction execution using Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>Unprivileged Execute-never (UXN)</td>
<td><p>The translation regime supports two privilege levels.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions">Stage 1 instruction execution using Direct permissions</a>.</p></td>
</tr>
<tr class="even">
<td>Privileged Execute-never (PXN)</td>
<td><p>The EL1&amp;0 translation regime and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV, NV1} is {1, 1}.</p>
<p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of UXN is 0.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions">Stage 1 instruction execution using Direct permissions</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1">Additional behavior when HCR_EL2.NV is 1 and HCR_EL2.NV1 is 1</a>.</p></td>
</tr>
<tr class="odd">
<td>PIIndex[3]</td>
<td><p>Stage 1 Indirect permissions enabled, regardless of other feature settings.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions">Stage 1 Indirect permissions</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="3">[53]</td>
<td><span class="small">RES0</span></td>
<td><p>One of the following:</p>
<ul>
<li><p>The translation regime supports a single privilege level.</p></li>
<li><p>The EL1&amp;0 translation regime and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV, NV1} is {1, 1}.</p></li>
</ul>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions">Stage 1 instruction execution using Direct permissions</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-3-Additional-behavior-when-HCR-EL2-NV-is-1-and-HCR-EL2-NV1-is-1?lang=en#mdsec_additional_behavior_when_hcr_el2_nv_is_1_and_hcr_el2_nv1_is_1">Additional behavior when HCR_EL2.NV is 1 and HCR_EL2.NV1 is 1</a>.</p></td>
</tr>
<tr class="odd">
<td>PXN</td>
<td><p>The translation regime supports two privilege levels.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_instruction_execution_using_direct_permissions">Stage 1 instruction execution using Direct permissions</a>.</p></td>
</tr>
<tr class="even">
<td>PIIndex[2]</td>
<td><p>Stage 1 Indirect permissions enabled, regardless of other feature settings.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions">Stage 1 Indirect permissions</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[52]</td>
<td>Contiguous</td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch">PnCH</a> is 0.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.</p></td>
</tr>
<tr class="even">
<td>Protected</td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch">PnCH</a> is 1.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute">Stage 1 Protected Attribute</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[51]</td>
<td>Dirty bit modifier (DBM)</td>
<td><p>Stage 1 Indirect permissions are disabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state">Hardware management of the dirty state</a>.</p></td>
</tr>
<tr class="even">
<td>PIIndex[1]</td>
<td><p>Stage 1 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions">Stage 1 Indirect permissions</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[50]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti">FEAT_BTI</a> is not implemented.</td>
</tr>
<tr class="even">
<td>Guarded Page (GP)</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti">FEAT_BTI</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_btype" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_btype">PSTATE.BTYPE</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[49:48]</td>
<td><span class="small">RES0</span></td>
<td><p>One of the following:</p>
<ul>
<li><p>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 0.</p></li>
<li><p>The 64KB translation granule is used.</p></li>
</ul></td>
</tr>
<tr class="even">
<td>OAB[49:48]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 1.</td>
</tr>
<tr class="odd">
<td rowspan="7">Block[47:17]</td>
<td>OAB[47:39]</td>
<td><p>The 4KB translation granule, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 1, and the descriptor is a level 0 Block descriptor.</p>
<p>Descriptor bits [38:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:30]</td>
<td><p>The 4KB translation granule and the descriptor is a level 1 Block descriptor.</p>
<p>Descriptor bits [29:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:21]</td>
<td><p>The 4KB translation granule and the descriptor is a level 2 Block descriptor.</p>
<p>Descriptor bits [20:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:36]</td>
<td><p>The 16KB translation granule, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 1, and the descriptor is a level 1 Block descriptor.</p>
<p>Descriptor bits [35:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:25]</td>
<td><p>The 16KB translation granule and the descriptor is a level 2 Block descriptor.</p>
<p>Descriptor bits [24:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:42]</td>
<td><p>The 64KB translation granule, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented, and the descriptor is a level 1 Block descriptor.</p>
<p>Descriptor bits [41:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:29]</td>
<td><p>The 64KB translation granule and the descriptor is a level 2 Block descriptor.</p>
<p>Descriptor bits [28:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">Block[16]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is not implemented.</td>
</tr>
<tr class="odd">
<td>nT</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry">Table and Block entry</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">Block[15:12]</td>
<td><span class="small">RES0</span></td>
<td><p>One of the following:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is not implemented.</p></li>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented, and the 4KB or 16KB translation granule is used.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td>OAB[51:48]</td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented and the 64KB translation granule is used.</td>
</tr>
<tr class="even">
<td rowspan="4">Page[47:12]</td>
<td>OAB[47:12]</td>
<td>The 4KB translation granule is used.</td>
</tr>
<tr class="odd">
<td>OAB[47:14]</td>
<td><p>The 16KB translation granule is used.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:16]</td>
<td><p>The 64KB translation granule and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is not implemented.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:16]: OAB[51:48]</td>
<td>The 64KB translation granule and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented.</td>
</tr>
<tr class="even">
<td rowspan="4">[11]</td>
<td><span class="small">RES0</span></td>
<td>The translation regime supports a single privilege level and the Security state is not Root state.</td>
</tr>
<tr class="odd">
<td>NSE</td>
<td><p>Root state.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_control_of_secure_or_non_secure_memory_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_control_of_secure_or_non_secure_memory_access">Controlling memory access Security state</a>.</p></td>
</tr>
<tr class="even">
<td>Not global (nG)</td>
<td><p>The translation regime supports two privilege levels.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_global_and_process_specific_translation_table_entries" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_global_and_process_specific_translation_table_entries">Global and process-specific translation table entries</a>.</p></td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr2_elx">TCR2_ELx</a>.FNGy is 1, where y is {0, 1}.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#kdvgw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#kdvgw">R<sub>KDVGW</sub></a> in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_use_of_asids_and_vmids_to_reduce_tlb_maintenance_requirements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_use_of_asids_and_vmids_to_reduce_tlb_maintenance_requirements">Use of ASIDs and VMIDs to reduce TLB maintenance requirements</a>.</p></td>
</tr>
<tr class="even">
<td>[10]</td>
<td>Access flag (AF)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_the_access_flag">The Access flag</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[9:8]</td>
<td>Shareability (SH[1:0])</td>
<td><p>One of the following:</p>
<ul>
<li><p>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 0.</p></li>
<li><p>The 64KB translation granule is used.</p></li>
</ul>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-2-Stage-1-Shareability-attributes?lang=en#mdsec_stage_1_shareability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-2-Stage-1-Shareability-attributes?lang=en#mdsec_stage_1_shareability_attributes">Stage 1 Shareability attributes</a>.</p></td>
</tr>
<tr class="even">
<td>OAB[51:50]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 1.</td>
</tr>
<tr class="odd">
<td rowspan="2">[7]</td>
<td>AP[2]</td>
<td><p>Stage 1 Indirect permissions are disabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_data_accesses_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_data_accesses_using_direct_permissions">Stage 1 data accesses using Direct permissions</a>.</p></td>
</tr>
<tr class="even">
<td>nDirty</td>
<td><p>Stage 1 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state">The dirty state</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="3">[6]</td>
<td><span class="small">RES1</span></td>
<td>Stage 1 Indirect permissions are disabled and the translation regime supports a single privilege level.</td>
</tr>
<tr class="even">
<td>AP[1]</td>
<td><p>Stage 1 Indirect permissions are disabled and the translation regime supports two privilege levels.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_data_accesses_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_data_accesses_using_direct_permissions">Stage 1 data accesses using Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>PIIndex[0]</td>
<td><p>Stage 1 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_indirect_permissions">Stage 1 Indirect permissions</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">[5]</td>
<td><span class="small">RES0</span></td>
<td>The access is from Non-secure state, or from Realm state using the EL1&amp;0 translation regime.</td>
</tr>
<tr class="odd">
<td>NS</td>
<td>The access is from Secure state, from Realm state using the EL2 or EL2&amp;0 translation regimes, or from Root state.</td>
</tr>
<tr class="even">
<td>[4:2]</td>
<td>AttrIndx[2:0]</td>
<td>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes">Stage 1 memory type and Cacheability attributes</a>.</td>
</tr>
<tr class="odd">
<td rowspan="2">[1]</td>
<td>Block descriptor</td>
<td>0, for lookup levels less than lookup level 3.</td>
</tr>
<tr class="even">
<td>Page descriptor</td>
<td>1, for lookup level 3.</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-52 Stage 1 VMSAv8-64 Block and Page descriptor fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BJRZD</sub>  
<div id="bjrzd">

For a stage 2 translation, the following figure shows the attribute fields in VMSAv8-64 Block descriptors and Page descriptors, split into upper attributes and lower attributes.

<div id="fig_mdfig_bpdescriptorstage2attr" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-17 Stage 2 attribute fields in VMSAv8-64 Block and Page descriptors</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1b8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1b8" alt="Stage 2 attribute fields in VMSAv8-64 Block and Page descriptors" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DMBGN</sub>  
<div id="dmbgn">

For stage 2 translations, the following table defines the fields in the VMSAv8-64 Block and Page descriptors. In this table, OAB is the OA base that is appended to the IA supplied to the translation stage to produce the final OA supplied by the translation stage.

<div>

<table id="tbl_mdtbl_stage_2_block_page_descriptor_fields">
<caption>Table D8-53 Stage 2 VMSAv8-64 Block and Page descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">[63]</td>
<td><span class="small">RES0</span></td>
<td><p>One of the following:</p>
<ul>
<li><p>Non-secure or Secure state.</p></li>
<li><p>Realm state and the descriptor NS field is 1.</p></li>
</ul></td>
</tr>
<tr class="even">
<td>Alternate MECID (AMEC)</td>
<td><p>Realm state and the descriptor NS field is 0.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-12-Memory-Encryption-Contexts-extension?lang=en#mdsec_mec_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-12-Memory-Encryption-Contexts-extension?lang=en#mdsec_mec_extension">Memory Encryption Contexts extension</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="3">[62:60]</td>
<td>Reserved for use by a System MMU</td>
<td><p>One of the following:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is not implemented.</p></li>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is implemented and the PBHA bit is not enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p></li>
</ul></td>
</tr>
<tr class="even">
<td>PBHA[3:1]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is implemented and the PBHA bit is enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes">Page Based Hardware attributes</a>.</p></td>
</tr>
<tr class="odd">
<td>POIndex[3:1]</td>
<td><p>Stage 2 Overlay permissions enabled, regardless of other feature settings.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions">Stage 2 Overlay permissions</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="3">[59]</td>
<td><span class="small">IGNORED</span></td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is implemented and the PBHA bit is enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes">Page Based Hardware attributes</a>.</p></td>
</tr>
<tr class="odd">
<td>PBHA[0]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> is implemented and PBHA bit is enabled by the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HWU<em>nn</em> control bit.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes">Page Based Hardware attributes</a>.</p></td>
</tr>
<tr class="even">
<td>POIndex[0]</td>
<td><p>Stage 2 Overlay permissions enabled, regardless of other feature settings.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions">Stage 2 Overlay permissions</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[58]</td>
<td>Reserved for software use</td>
<td><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.AssuredOnly is 0.</td>
</tr>
<tr class="even">
<td>AssuredOnly</td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.AssuredOnly is 1.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_assured_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_assured_translation">Assured translation</a>.</p></td>
</tr>
<tr class="odd">
<td>[57:56]</td>
<td>Reserved for software use</td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[55]</td>
<td>Non-secure (NS)</td>
<td><p>Realm state.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_control_of_secure_or_non_secure_memory_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_control_of_secure_or_non_secure_memory_access">Controlling memory access Security state</a>.</p></td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td>Security state other than Realm state.</td>
</tr>
<tr class="even">
<td rowspan="3">[54]</td>
<td>Execute-never (XN)</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx">FEAT_XNX</a> is not implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_instruction_execution_using_direct_permissions">Stage 2 instruction execution using Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>XN[1]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx">FEAT_XNX</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_instruction_execution_using_direct_permissions">Stage 2 instruction execution using Direct permissions</a>.</p></td>
</tr>
<tr class="even">
<td>PIIndex[3]</td>
<td><p>Stage 2 Indirect permissions enabled, regardless of other feature settings.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions">Stage 2 Indirect permissions</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="3">[53]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx">FEAT_XNX</a> is not implemented.</td>
</tr>
<tr class="even">
<td>XN[0]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx">FEAT_XNX</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_instruction_execution_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_instruction_execution_using_direct_permissions">Stage 2 instruction execution using Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>PIIndex[2]</td>
<td><p>Stage 2 Indirect permissions enabled, regardless of other feature settings.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions">Stage 2 Indirect permissions</a>.</p></td>
</tr>
<tr class="even">
<td>[52]</td>
<td>Contiguous</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[51]</td>
<td>Dirty bit modifier (DBM)</td>
<td><p>Stage 2 Indirect permissions are disabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_hardware_management_of_the_dirty_state">Hardware management of the dirty state</a>.</p></td>
</tr>
<tr class="even">
<td>PIIndex[1]</td>
<td><p>Stage 2 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions">Stage 2 Indirect permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>[50]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[49:48]</td>
<td><span class="small">RES0</span></td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 0, or the 64KB translation granule.</td>
</tr>
<tr class="odd">
<td>OAB[49:48]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1.</td>
</tr>
<tr class="even">
<td rowspan="7">Block[47:17]</td>
<td>OAB[47:39]</td>
<td><p>The 4KB translation granule, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1, and the descriptor is a level 0 Block descriptor.</p>
<p>Descriptor bits [38:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:30]</td>
<td><p>The 4KB translation granule and the descriptor is a level 1 Block descriptor.</p>
<p>Descriptor bits [29:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:21]</td>
<td><p>The 4KB translation granule and the descriptor is a level 2 Block descriptor.</p>
<p>Descriptor bits [20:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:36]</td>
<td><p>The 16KB translation granule, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 1, and the descriptor is a level 1 Block descriptor.</p>
<p>Descriptor bits [35:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:25]</td>
<td><p>The 16KB translation granule and the descriptor is a level 2 Block descriptor.</p>
<p>Descriptor bits [24:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:42]</td>
<td><p>The 64KB translation granule, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented, and the descriptor is a level 1 Block descriptor.</p>
<p>Descriptor bits [41:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:29]</td>
<td><p>The 64KB translation granule and the descriptor is a level 2 Block descriptor.</p>
<p>Descriptor bits [28:17] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">Block[16]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is not implemented.</td>
</tr>
<tr class="even">
<td>nT</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry">Table and Block entry</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">Block[15:12]</td>
<td><span class="small">RES0</span></td>
<td><p>One of the following:</p>
<ul>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is not implemented.</p></li>
<li><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented, and the 4KB or 16KB translation granule is used.</p></li>
</ul></td>
</tr>
<tr class="even">
<td>OAB[51:48]</td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented and the 64KB translation granule is used.</td>
</tr>
<tr class="odd">
<td rowspan="4">Page[47:12]</td>
<td>OAB[47:12]</td>
<td>The 4KB translation granule is used.</td>
</tr>
<tr class="even">
<td>OAB[47:14]</td>
<td><p>The 16KB translation granule is used.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[47:16]</td>
<td><p>The 64KB translation granule and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is not implemented.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[47:16]: OAB[51:48]</td>
<td>The 64KB translation granule and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented.</td>
</tr>
<tr class="odd">
<td rowspan="2">[11]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is not implemented.</td>
</tr>
<tr class="even">
<td>FnXS</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier">XS attribute modifier</a>.</p></td>
</tr>
<tr class="odd">
<td>[10]</td>
<td>Access flag (AF)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_the_access_flag">The Access flag</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">[9:8]</td>
<td>Shareability (SH[1:0])</td>
<td><p>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#tbl_mdtbl_common_system_register_abbreviations">TCR_ELx</a>.DS is 0, or the 64KB translation granule.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-7-Stage-2-Shareability-attributes?lang=en#mdsec_stage_2_shareability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-7-Stage-2-Shareability-attributes?lang=en#mdsec_stage_2_shareability_attributes">Stage 2 Shareability attributes</a>.</p></td>
</tr>
<tr class="odd">
<td>OAB[51:50]</td>
<td>The 4KB or 16KB translation granule is used, and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 1.</td>
</tr>
<tr class="even">
<td rowspan="2">[7]</td>
<td>S2AP[1]</td>
<td><p>Stage 2 Indirect permissions are disabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_data_accesses_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_data_accesses_using_direct_permissions">Stage 2 data accesses using Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>Dirty</td>
<td><p>Stage 2 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state">The dirty state</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">[6]</td>
<td>S2AP[0]</td>
<td><p>Stage 2 Indirect permissions are disabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_data_accesses_using_direct_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_data_accesses_using_direct_permissions">Stage 2 data accesses using Direct permissions</a>.</p></td>
</tr>
<tr class="odd">
<td>PIIndex[0]</td>
<td><p>Stage 2 Indirect permissions are enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_indirect_permissions">Stage 2 Indirect permissions</a>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">[5]</td>
<td><span class="small">RES0</span></td>
<td>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 1.</td>
</tr>
<tr class="odd">
<td>MemAttr[3]</td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled">Stage 2 memory type and Cacheability attributes when FWB is disabled</a>.</p></td>
</tr>
<tr class="even">
<td>[4:2]</td>
<td>MemAttr[2:0]</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled">Stage 2 memory type and Cacheability attributes when FWB is disabled</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-6-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-enabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-6-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-enabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_enabled">Stage 2 memory type and Cacheability attributes when FWB is enabled</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[1]</td>
<td>Block descriptor</td>
<td>0, for lookup levels less than lookup level 3.</td>
</tr>
<tr class="even">
<td>Page descriptor</td>
<td>1, for lookup level 3.</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-53 Stage 2 VMSAv8-64 Block and Page descriptor fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GKSKW</sub>  
<div id="gkskw">

The VMSAv8-64 Block descriptor and Page descriptor format defines the data Access Permissions bits, AP\[2:1\], and does not define an AP\[0\] bit.

</div>

</div>

###### D8.3.1.3 VMSAv8-64 Invalid descriptor format

<div class="documents-inline-definition-list">

R <sub>VRYZC</sub>  
<div id="vryzc">

For stage 1 translations, the following table defines the fields in the VMSAv8-64 Invalid descriptor. <span class="small">IGNORED</span> fields are available for software use.

<div>

<table>
<caption>Table D8-54 Stage 1 VMSAv8-64 Invalid descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>[63:53]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[52]</td>
<td><span class="small">IGNORED</span></td>
<td>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch">PnCH</a> is 0.</td>
</tr>
<tr class="odd">
<td>Protected</td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdterm_pnch">PnCH</a> is 1.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute">Stage 1 Protected Attribute</a>.</p></td>
</tr>
<tr class="even">
<td>[51:1]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Invalid descriptor</td>
<td>0.</td>
</tr>
</tbody>
</table>

Table D8-54 Stage 1 VMSAv8-64 Invalid descriptor fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYLCV</sub>  
<div id="jylcv">

For stage 2 translations, the following table defines the fields in the VMSAv8-64 Invalid descriptor. <span class="small">IGNORED</span> fields are available for software use.

<div>

| Bit position | Field                              | Condition |
|--------------|------------------------------------|-----------|
| \[63:1\]     | <span class="small">IGNORED</span> | \-        |
| \[0\]        | Invalid descriptor                 | 0\.       |

Table D8-55 Stage 2 VMSAv8-64 Invalid descriptor fields

</div>

</div>

</div>
