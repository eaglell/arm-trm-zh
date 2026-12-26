##### ​D8.2.5 Translation table and translation
table lookup properties

##### D8.2.5 Translation table and translation table lookup properties

<div class="documents-inline-definition-list">

I <sub>SLRTY</sub>  
<div id="slrty">

Translation table and translation table lookup properties include the table size, table alignment, table endianness, and memory attributes.

</div>

</div>

###### D8.2.5.1 Translation table size

<div class="documents-inline-definition-list">

R <sub>YDJDH</sub>  
<div id="ydjdh">

The descriptor size in a translation table entry is one of the following:

- For the VMSAv8-64 translation system, an eight-byte, or 64-bit, object.

- For the VMSAv9-128 translation system, a 16-byte, or 128-bit, object.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WDRNX</sub>  
<div id="wdrnx">

If *n* is the number of bits resolved by a lookup level, then the number of translation table entries required at that lookup level is 2<sup>n</sup>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NVTHS</sub>  
<div id="nvths">

The size of a translation table in bytes is determined by multiplying the number of entries by the descriptor size.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZMLQD</sub>  
<div id="zmlqd">

The maximum number of translation table entries is determined by the translation granule size, which is defined by one of the following:

- For a stage 1 translation that supports one VA range, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TG0.

- For a stage 1 translation that can support two VA ranges, all of the following:

  - For the lower VA range, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TG0.

  - For the upper VA range, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TG1.

- For a stage 2 translation in the Non-secure EL1&0 translation regime, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.TG0.

- For a stage 2 translation in the Secure EL1&0 translation regime, one of the following:

  - If the stage 2 IA is a Non-secure IPA, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.TG0.

  - If the stage 2 IA is a Secure IPA, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.TG0.

- For a stage 2 translation in the Realm EL1&0 translation regime, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.TG0.

</div>

</div>

###### D8.2.5.2 Translation table alignment

<div class="documents-inline-definition-list">

R <sub>KBLCR</sub>  
<div id="kblcr">

A translation table is required to be aligned to one of the following:

- For the VMSAv8-64 translation system, if the translation table has fewer than eight entries and an OA size greater than 48 bits is used, then the table is aligned to 64 bytes.

- Otherwise, the translation table is aligned to the size of that translation table.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TBPFK</sub>  
<div id="tbpfk">

Only when all of the following are true is it possible to have fewer than 8 translation table entries:

- The translation table is at the initial lookup level.

- Concatenated translation tables are not used.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VCLZN</sub>  
<div id="vclzn">

If concatenated translation tables are used, then the concatenated translation tables are required to be aligned to the overall size of the memory occupied by the concatenated translation tables.

</div>

</div>

###### D8.2.5.3 Translation table lookup endianness

<div class="documents-inline-definition-list">

I <sub>LBMWQ</sub>  
<div id="lbmwq">

When a translation table lookup reads a translation table entry, all of the following apply:

- If the VMSAv8-64 translation system is used, the read is an 8-byte single-copy atomic access.

- If the VMSAv9-128 translation system is used, the read is a 16-byte single-copy atomic access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FDKMS</sub>  
<div id="fdkms">

The endianness of a translation table lookup is determined by the appropriate <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE bit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PZVGH</sub>  
<div id="pzvgh">

Changing an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE bit requires synchronization before the change is guaranteed to be visible to subsequent operations.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QJDJV</sub>  
<div id="qjdjv">

Arm does not recommend changing an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE bit unless one or more of the following apply:

- The translation table lookups affected by the modified <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE bit belong to an out-of-context translation regime.

- For any translation stage affected by the modified <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EE bit, address translation is disabled.

</div>

</div>

###### D8.2.5.4 Translation table lookup memory attributes

<div class="documents-inline-definition-list">

I <sub>TXCPH</sub>  
<div id="txcph">

For a translation table lookup in an address translation stage, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a> and VTCR_EL2 registers determine the memory Cacheability and Shareability attributes that apply.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZZSYD</sub>  
<div id="zzsyd">

For a translation table lookup in an address translation stage, the required memory type is Normal memory.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RMDMS</sub>  
<div id="rmdms">

For a two stage translation regime, when a translation table lookup from stage 1 occurs, all of the following apply:

- Arm recommends that the stage 2 translation of the stage 1 translation table lookup does not map to Device memory.

- Software can configure <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.PTW to protect stage 2 table walks from mapping stage 1 translation tables to Device memory.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-4-MMU-fault-checking-sequence?lang=en#mdsec_stage_2_fault_on_a_stage_1_translation_table_walk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts/-D8-15-4-MMU-fault-checking-sequence?lang=en#mdsec_stage_2_fault_on_a_stage_1_translation_table_walk">Stage 2 fault on a stage 1 translation table walk</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XGXKR</sub>  
<div id="xgxkr">

When memory locations that hold the translation tables are accessed by software, and the memory accesses and the translation table walks have mismatched memory attributes, the behavior is the same as different memory accesses to the same memory location using mismatched memory attributes.

For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd">Mismatched memory attributes</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BSKKL</sub>  
<div id="bskkl">

Arm recommends that the memory attributes applied by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a> to the translation tables are the same as the attributes that are applied by other accesses to the memory that holds the translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WVTXS</sub>  
<div id="wvtxs">

For more information on Normal and Device memory and on the Cacheability and Shareability attributes, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha">Memory types and attributes</a>.

</div>

</div>
