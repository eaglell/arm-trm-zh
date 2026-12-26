##### ​D8.5.1
The Access flag

##### D8.5.1 The Access flag

<div class="documents-inline-definition-list">

R <sub>XFXTY</sub>  
<div id="xfxty">

The AF in a Block descriptor and Page descriptor indicates one of the following:

- If the value is 0, then the memory region has not been accessed since the value of AF was last set to 0.

- If the value is 1, then the memory region has been accessed since the value of AF was last set to 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DWZCQ</sub>  
<div id="dwzcq">

Descriptors with AF set to zero can never be cached in a TLB.

For more information about when translation table entries are permitted to be cached in a TLB, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers?lang=en#mdsec_translation_lookaside_buffers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers?lang=en#mdsec_translation_lookaside_buffers">Translation Lookaside Buffers</a>.

</div>

</div>

###### D8.5.1.1 Software management of the Access flag

<div class="documents-inline-definition-list">

I <sub>CDQDG</sub>  
<div id="cdqdg">

If the AF is not managed by hardware, software management of the AF is required.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SWTYY</sub>  
<div id="swtyy">

For an implementation that does not manage the AF in hardware, when an attempt is made to translate an address using a descriptor with an AF of 0, an Access flag fault is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FDYZF</sub>  
<div id="fdyzf">

For an implementation that does not manage the AF in hardware, when an Access flag fault is generated, software is expected to set the AF to 1 in the descriptor that generated the fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KQMYT</sub>  
<div id="kqmyt">

Setting the AF to 1 prevents the Access flag fault from being generated the next time an attempt is made to translate an address using that descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HQBRF</sub>  
<div id="hqbrf">

When software sets the AF to 1, there is no requirement to perform TLB invalidation after setting the flag because entries with an AF set to 0 are never held in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BMRWH</sub>  
<div id="bmrwh">

If a system incorporates components that can autonomously update translation table entries that are shared with the PE, then any changes by system software to translation table entries with an AF of 0 should avoid the possibility of simultaneous updates. This excludes changes to the AF value. For example, this can be done by using a Load-Exclusive/Store-Exclusive loop or an atomic compare-and-swap operation.

</div>

</div>

###### D8.5.1.2 Hardware management of the Access flag

<div class="documents-inline-definition-list">

R <sub>WMGCW</sub>  
<div id="wmgcw">

All statements in this section require implementation of the <span class="small">OPTIONAL</span> feature, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_haf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_haf">FEAT_HAF</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LFTXR</sub>  
<div id="lftxr">

When the PE performs a hardware update of the AF, it sets the AF to 1 in the corresponding descriptor in memory, in a coherent manner, using an atomic read-modify-write of that descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HDHQG</sub>  
<div id="hdhqg">

For a translation stage, if the value of the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HA is 1, then AF hardware management is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BDRJG</sub>  
<div id="bdrjg">

For each translation stage, AF hardware management can be enabled independently.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HDTRB</sub>  
<div id="hdtrb">

If AF hardware management is enabled, then hardware updates the AF when a memory access is made using a Block descriptor or Page descriptor and all of the following apply:

- The access does not generate an Alignment fault based on the memory type, or a Permission fault.

- If AF hardware management was disabled or not implemented, the access would have generated an Access flag fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QSPMS</sub>  
<div id="qspms">

If AF hardware management is enabled, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether hardware updates the AF when a memory access is made using a Block descriptor or Page descriptor and all of the following apply:

- The access generates an Alignment fault based on the memory type, a Permission fault, or any fault that has a lower priority than a Permission fault from that stage of translation.

- If AF hardware management were disabled or not implemented, the access would have generated an Access flag fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RGQLZ</sub>  
<div id="rgqlz">

If hardware does not update the AF from 0 to 1, then the descriptor is not permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNHWC</sub>  
<div id="vnhwc">

If AF hardware management is enabled in one or both translation stages, then when a memory access occurs, one or more of the following can be updated:

- The stage 1 AF.

- Each of the stage 2 AFs used to translate the IPAs associated with the stage 1 translation table walk and the OA.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CVNQR</sub>  
<div id="cvnqr">

For stage 1 translations, if AF hardware management is enabled, then when stage 2 translation does not permit access to the OA returned by the stage 1 translation, it is permitted, but not required, for the stage 1 AF to be updated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MYQJN</sub>  
<div id="myqjn">

For stage 2 translations, if AF hardware management is enabled, then when stage 1 translation does not permit access, it is permitted, but not required, for the stage 2 AF to be updated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LHQRX</sub>  
<div id="lhqrx">

If AF hardware management is enabled and a speculative access is successfully translated, then it is permitted, but not required, for hardware to update the AF.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GGYFS</sub>  
<div id="ggyfs">

When a speculative access occurs, the rules determining the AF hardware update apply.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GXGPN</sub>  
<div id="gxgpn">

When the translation of an architecturally executed memory access occurs, the architecture requires that AF is set to 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LLCCB</sub>  
<div id="llccb">

When a translation occurs, the AF is permitted to be set to 1 even in the case where no architecturally executed memory access occurs. This could be due to a speculative memory access.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PJWQY</sub>  
<div id="pjwqy">

When hardware updates of the Access Flag are enabled, it is permitted to update the Access Flag speculatively. This is not affected by the granule protection check on the output address of the translation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XQSMX</sub>  
<div id="xqsmx">

For an address translation stage, if AF hardware management is enabled, then when an address translation instruction is executed, all of the following apply:

- Hardware is permitted, but not required, to update the AF in the Block or Page descriptor that resolves the translation.

- If hardware attempts to update the AF and the update generates a fault, it is <span class="small">IMPLEMENTATION DEFINED</span> whether this is reported as a Data Abort or not.

- If a Data Abort does not occur, then the instruction reports a result in the PAR as if the descriptors used to translate the address have an AF value of 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZWQRX</sub>  
<div id="zwqrx">

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-2-Using-break-before-make-when-updating-translation-table-entries?lang=en#mdsec_using_break_before_make_when_updating_translation_table_entries" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-2-Using-break-before-make-when-updating-translation-table-entries?lang=en#mdsec_using_break_before_make_when_updating_translation_table_entries">Using break-before-make when updating translation table entries</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KJBFT</sub>  
<div id="kjbft">

If an implementation does not generate Access flag faults for cache maintenance by VA instructions, it is not required to perform hardware updates of AF for those cache maintenance instructions.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-3-MMU-faults-generated-by-cache-maintenance-operations?lang=en#mdsec_mmu_faults_generated_by_cache_maintenance_operations">MMU faults generated by cache maintenance operations</a>.

</div>

</div>

###### D8.5.1.3 Hardware management of the Table descriptor Access Flag

<div class="documents-inline-definition-list">

R <sub>LWKQH</sub>  
<div id="lwkqh">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_haft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_haft">FEAT_HAFT</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PJFRD</sub>  
<div id="pjfrd">

All statements in this section apply when the translation stage uses VMSAv8-64 or VMSAv9-128. They do not apply when the translation stage uses VMSAv8-32.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HZHJT</sub>  
<div id="hzhjt">

Software management of the Table descriptor AF is not supported, and no Access Flag fault is generated from Table descriptors.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FWSJH</sub>  
<div id="fwsjh">

For a translation stage, the *Hardware managed Access Flag for Tables* (HAFT) value is determined according to the following table:

<div>

| Translation stage | Translation regime | HAFT value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------------------|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stage 1           | EL1&0              | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1">TCR2_EL1</a>.HAFT |
|                   | EL2&0              | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.HAFT |
|                   | EL2                | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.HAFT |
|                   | EL3                | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.HAFT                        |
| Stage 2           | EL1&0              | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.HAFT |

Table D8-89 Determination of HAFT value

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SNVTX</sub>  
<div id="snvtx">

For a translation stage, if the value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.HA is 0, then the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the corresponding HAFT is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HTTKB</sub>  
<div id="httkb">

The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of HAFT is permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCTVZ</sub>  
<div id="yctvz">

The HAFT value determines whether the Table descriptor AF is managed by hardware, as shown in the following table:

<div>

| HAFT value | Meaning                                                    |
|------------|------------------------------------------------------------|
| 0          | There is no AF in Table descriptors.                       |
| 1          | Hardware management of the Table descriptor AF is enabled. |

Table D8-90 Meaning of HAFT value

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PDQYR</sub>  
<div id="pdqyr">

Table descriptor AF hardware management can be enabled for each translation stage independently.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BCWSB</sub>  
<div id="bcwsb">

When the PE performs a hardware update of the Table descriptor AF, it sets the AF to 1 in the corresponding descriptor in memory, in a coherent manner, using an atomic read-modify-write of that descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZGNSH</sub>  
<div id="zgnsh">

If Table descriptor AF hardware management is enabled at a translation stage, then a speculative memory access is permitted to cause a hardware update to set the AF to 1 in any Table descriptor that is accessed during the translation table walk for the access and for which the AF is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MDMYP</sub>  
<div id="mdmyp">

When a speculative access occurs, the rules determining the Table descriptor AF hardware update apply.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CGKWB</sub>  
<div id="cgkwb">

For an architecturally executed <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#term_memory_effect">Memory Effect</a> whose address is translated by a translation stage with Table descriptor AF hardware management enabled, the PE is required to set the AF to 1 in all Table descriptors accessed during the translation table walk for that access that have the AF set to 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FBZPR</sub>  
<div id="fbzpr">

When an address translation instruction is executed, for a translation stage with Table descriptor AF hardware management enabled, the PE is required to set AF to 1 in all Table descriptors accessed during the translation table walk that have the AF set to 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XYNNS</sub>  
<div id="xynns">

For a translation stage with Table descriptor AF hardware management enabled, if the AF is updated in a Table descriptor, Block descriptor, or Page descriptor, then all Table descriptors that are accessed from memory leading up to that descriptor in the translation table walk are required to either already have AF set to 1 or update AF to 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QYLZN</sub>  
<div id="qylzn">

For information on the memory ordering requirements and restrictions on the memory types when hardware updates the Table descriptor AF, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables?lang=en#mdsec_hardware_updates_to_the_translation_tables" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables?lang=en#mdsec_hardware_updates_to_the_translation_tables">Hardware updates to the translation tables</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VPNMG</sub>  
<div id="vpnmg">

Updates to the stage 1 Table descriptors are subject to stage 2 permission checks.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JFCYB</sub>  
<div id="jfcyb">

For a translation stage with Table descriptor AF hardware management enabled, a Table descriptor with AF set to 0 is not permitted to be cached in a TLB.

</div>

</div>
