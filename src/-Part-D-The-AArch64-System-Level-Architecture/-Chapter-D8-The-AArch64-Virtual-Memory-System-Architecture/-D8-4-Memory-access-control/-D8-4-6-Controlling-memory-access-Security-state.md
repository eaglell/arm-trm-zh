##### ​D8.4.6 Controlling memory access Security
state

##### D8.4.6 Controlling memory access Security state

<div class="documents-inline-definition-list">

I <sub>RLRVY</sub>  
<div id="rlrvy">

The Non-secure, NS, bit in Block descriptors and Page descriptors, and the Non-secure table, NSTable, bit in Table descriptors are used to provide control over accesses from Secure state to Secure and Non-secure memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PRTVS</sub>  
<div id="prtvs">

In this section and subsections, *IPA or PA space* refers to the OA space of stage 1 translations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KZLVM</sub>  
<div id="kzlvm">

For a Secure translation regime, if the translation table entry is in Secure IPA or PA space, then the Block descriptor and Page descriptor NS determines all of the following:

- If NS is 0, an access to the OA specified by the descriptor is to Secure IPA or PA space.

- If NS is 1, an access to the OA specified by the descriptor is to Non-secure IPA or PA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LXLSC</sub>  
<div id="lxlsc">

For all of the following, if a Block or Page descriptor has NS set to 1, then the OA is in the Non-secure PA space. Otherwise, the OA is in the Realm PA space:

- Stage 1 translation in the Realm EL2 translation regime.

- Stage 1 translation in the Realm EL2&0 translation regime.

- Stage 2 translation in the Realm EL1&0 translation regime.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QMLYQ</sub>  
<div id="qmlyq">

If the stage 2 translation for a Realm stage 1 translation table walk resolves to an address not in the Realm PA space, it causes a stage 2 Permission fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VZYQL</sub>  
<div id="vzyql">

For a Non-secure translation regime, the NS and NSTable bits are <span class="small">RES0</span> and the OA or next-level table base address is in Non-secure IPA or PA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FKJXR</sub>  
<div id="fkjxr">

For a Secure translation regime, when the descriptor is fetched from Non-secure IPA or PA space, all of the following apply to the descriptor:

- The descriptor NS and NSTable bits exist but they are SBZ instead of <span class="small">RES0</span>.

- The OA or next-level table base address specified by the descriptor is in Non-secure IPA or PA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QSJJS</sub>  
<div id="qsjjs">

For the EL3 stage 1 translation regime, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, then the NS field in a Block descriptor or Page descriptor determines the output PA space as shown in the following table:

<div>

| NS  | Output PA space |
|-----|-----------------|
| 0   | Secure.         |
| 1   | Non-secure.     |

Table D8-87 Output PA space

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XTYPW</sub>  
<div id="xtypw">

For the EL3 stage 1 translation regime, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then the NSE and NS fields in a Block descriptor or Page descriptor determine the output PA space as shown in the following table:

<div>

| NSE | NS  | Output PA space                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-----|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0   | 0   | If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is implemented, then Secure. Otherwise, Non-secure. |
| 0   | 1   | Non-secure.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 1   | 0   | Root.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 1   | 1   | Realm.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

Table D8-88 Output PA space

</div>

</div>

</div>

###### D8.4.6.1 Hierarchical control of Secure or Non-secure memory accesses

<div class="documents-inline-definition-list">

R <sub>WGTQD</sub>  
<div id="wgtqd">

For a Secure translation regime, when a Table descriptor is accessed from a stage 1 translation table in Secure IPA or PA space, the NSTable field determines all of the following:

- If NSTable is 0, the next-level translation table address in the Table descriptor is in Secure IPA or PA space.

- If NSTable is 1, the next-level translation table address in the Table descriptor is in Non-secure IPA or PA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YPMZG</sub>  
<div id="ypmzg">

If the next-level translation table address in the Table descriptor is in Non-secure IPA or PA space, then the address specified by a descriptor in the next lookup-level translation table is in Non-secure IPA or PA space.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XGNKR</sub>  
<div id="xgnkr">

If stage 2 translation is enabled, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.SA, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.NSA, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.SW, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.NSW fields can map an IPA space to a PA space not matching the Security of the IPA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KRBNK</sub>  
<div id="krbnk">

If all of the following apply, then a stage 1 translation is treated as non-global, meaning the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of nG is 1, regardless of the actual value of the Block descriptor or Page descriptor nG bit:

- The stage 1 translation supports two privilege levels.

- The PE is in Secure state.

- NSTable is 1 at any level of the translation table walk.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_global_and_process_specific_translation_table_entries" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#mdsec_global_and_process_specific_translation_table_entries">Global and process-specific translation table entries</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TKPLZ</sub>  
<div id="tkplz">

The descriptor NSTable field affects all subsequent lookup levels and the translation IPA or PA space. When an NSTable field is changed, software is required to use a break-before-make sequence, including TLB maintenance for all lookup levels for the VA range translated by the descriptor.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance?lang=en#mdsec_tlb_maintenance" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance?lang=en#mdsec_tlb_maintenance">TLB maintenance</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-2-Using-break-before-make-when-updating-translation-table-entries?lang=en#mdsec_using_break_before_make_when_updating_translation_table_entries" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-2-Using-break-before-make-when-updating-translation-table-entries?lang=en#mdsec_using_break_before_make_when_updating_translation_table_entries">Using break-before-make when updating translation table entries</a>.

</div>

</div>
