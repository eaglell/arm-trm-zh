##### ​D8.7.1
The Contiguous bit

##### D8.7.1 The Contiguous bit

<div class="documents-inline-definition-list">

I <sub>LYNXC</sub>  
<div id="lynxc">

The Contiguous bit identifies a descriptor as belonging to a group of adjacent translation table entries that point to a contiguous OA range.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SKQHL</sub>  
<div id="skqhl">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the Contiguous bit in a Block descriptor or Page descriptor is 1, and the descriptor would otherwise be permitted to be cached in a TLB, then all of the following apply:

- The entry is permitted to be cached in a TLB as though it is one of a number of adjacent translation table entries that point to a contiguous OA range with consistent attributes and permissions.

- Software is required to ensure that all of the adjacent translation table entries for the contiguous region point to a contiguous OA range with consistent attributes and permissions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HMQXG</sub>  
<div id="hmqxg">

For VMSAv8-64 translation system, the Contiguous bit is <span class="small">RES0</span> and has an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of 0 in all of the following Block descriptors:

- For the 4KB translation granule, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1, then the Contiguous bit is <span class="small">RES0</span> in the level 0 Block descriptor of that translation regime.

- For the 16KB translation granule, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1, then the Contiguous bit is <span class="small">RES0</span> in the level 1 Block descriptor of that translation regime.

- For the 64KB translation granules, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented, then the Contiguous bit is <span class="small">RES0</span> in a level 1 Block descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CBXXM</sub>  
<div id="cbxxm">

For a lookup level in a translation granule using the VMSAv8-64 translation system, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the Contiguous bit is 1, then the entry is permitted to be cached in a TLB as though all of the properties shown in the following table apply:

<div>

| Translation granule | Block or Page lookup level | Number of adjacent translation table entries | Alignment boundary of adjacent translation table entries within the translation table | Alignment of contiguous OA range |
|---------------------|----------------------------|----------------------------------------------|---------------------------------------------------------------------------------------|----------------------------------|
| 4KB                 | 1                          | 16                                           | 128 bytes                                                                             | 16GB                             |
|                     | 2                          | 16                                           | 128 bytes                                                                             | 32MB                             |
|                     | 3                          | 16                                           | 128 bytes                                                                             | 64KB                             |
| 16KB                | 2                          | 32                                           | 256 bytes                                                                             | 1GB                              |
|                     | 3                          | 128                                          | 1KB                                                                                   | 2MB                              |
| 64KB                | 2                          | 32                                           | 256 bytes                                                                             | 16GB                             |
|                     | 3                          | 32                                           | 256 bytes                                                                             | 2MB                              |

Table D8-104 Permitted properties of caching a translation in a TLB when Effective value of Contiguous bit is 1, VMSAv8-64 translation system

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RLJBB</sub>  
<div id="rljbb">

For the VMSAv9-128 translation system, the Contiguous bit is <span class="small">RES0</span> and has an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of 0 in all of the following Block descriptors:

- For the 4KB translation granule, the level 0 Block descriptor of that translation regime.

- For the 64KB translation granule, the level 1 Block descriptor of that translation regime.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CMKCR</sub>  
<div id="cmkcr">

For a lookup level in a translation granule using the VMSAv9-128 translation system, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the Contiguous bit is 1, then the entry is permitted to be cached in a TLB as though all of the properties shown in the following table apply:

<div>

| Translation granule | Block or Page lookup level | Number of adjacent translation table entries | Alignment boundary of adjacent translation table entries within the translation table | Alignment of contiguous OA range |
|---------------------|----------------------------|----------------------------------------------|---------------------------------------------------------------------------------------|----------------------------------|
| 4KB                 | 1                          | 4                                            | 64 bytes                                                                              | 1GB                              |
|                     | 2                          | 16                                           | 256 bytes                                                                             | 16MB                             |
|                     | 3                          | 16                                           | 256 bytes                                                                             | 64KB                             |
| 16KB                | 1                          | 4                                            | 64 bytes                                                                              | 64GB                             |
|                     | 2                          | 16                                           | 256 bytes                                                                             | 256MB                            |
|                     | 3                          | 64                                           | 1KB                                                                                   | 1MB                              |
| 64KB                | 2                          | 64                                           | 1KB                                                                                   | 16GB                             |
|                     | 3                          | 16                                           | 256 bytes                                                                             | 1MB                              |

Table D8-105 Permitted properties of caching a translation in a TLB when Effective value of Contiguous bit is 1, VMSAv9-128 translation system

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JDLPG</sub>  
<div id="jdlpg">

For the initial lookup table in a translation regime that uses the VMSAv9-128 translation system, the following table shows how the *Disable Contiguous bit*, DisCH*n*, is determined:

<div>

| Translation Regime | VA Range (VA\[55\]) | DisCH                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|--------------------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EL1&0              | Lower (0)           | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1">TCR2_EL1</a>.DisCH0 |
|                    | Upper (1)           | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1">TCR2_EL1</a>.DisCH1 |
| EL2&0              | Lower (0)           | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.DisCH0 |
|                    | Upper (1)           | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-198-TCR2-EL2--Extended-Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr2_el2">TCR2_EL2</a>.DisCH1 |
| EL3                | \-                  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>.DisCH0                        |

Table D8-106 Determination of DisCHn for the initial lookup table

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WSVXT</sub>  
<div id="wsvxt">

For a translation regime that uses the VMSAv9-128 translation system, if the corresponding DisCH*n* field is 1, then the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the Contiguous bit in the initial lookup table Block and Page descriptors is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BBRTL</sub>  
<div id="bbrtl">

For the VMSAv9-128 translation system, if the DisCH field in the next level table descriptor is 1, then the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the Contiguous bit in the stage 1 next level Block and Page descriptors is 0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VNXYF</sub>  
<div id="vnxyf">

The architecture does not require descriptors with the Contiguous bit set to 1 to be cached as a single TLB entry for the contiguous region. To avoid TLB coherency issues, software is required to perform TLB maintenance on the entire address region that results from using the Contiguous bit.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CQTNL</sub>  
<div id="cqtnl">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of the Contiguous bit is 1, then hardware updates to the AF and dirty state can cause members in a group of contiguous translation table entries to have different AF, AP\[2\], and S2AP\[1\] values.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-5-Use-of-the-Contiguous-bit-with-hardware-updates-to-the-translation-tables?lang=en#mdsec_use_of_the_contiguous_bit_with_hardware_updates_to_the_translation_tables" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-5-Use-of-the-Contiguous-bit-with-hardware-updates-to-the-translation-tables?lang=en#mdsec_use_of_the_contiguous_bit_with_hardware_updates_to_the_translation_tables">Use of the Contiguous bit with hardware updates to the translation tables</a>.

</div>

</div>

###### D8.7.1.1 Misprogramming the Contiguous bit

<div class="documents-inline-definition-list">

R <sub>QTRPM</sub>  
<div id="qtrpm">

For all descriptors within the range indicated by one or more descriptors that have the Contiguous bit set to 1, if one or more of the contiguous translation table entries does not have the Contiguous bit set to 1, then this is misprogramming of the Contiguous bit, and a TLB might contain overlapping entries.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NGLXZ</sub>  
<div id="nglxz">

For a TLB lookup in a contiguous region mapped by translation table entries that have the Contiguous bit misprogrammed, that TLB lookup is permitted to produce one of the following:

- An OA, access permissions, and memory attributes that are consistent with any of the programmed translation table values.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml1">FEAT_BBML1</a> is not implemented, then an OA, access permissions, or memory attributes that are inconsistent with any of the programmed translation table values. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-3-Support-levels-for-changing-table-or-block-size?lang=en#mdsec_support_levels_for_changing_block_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-3-Support-levels-for-changing-table-or-block-size?lang=en#mdsec_support_levels_for_changing_block_size">Support levels for changing table or block size</a>.

- A TLB conflict abort.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JQQTC</sub>  
<div id="jqqtc">

For a TLB lookup in a contiguous region mapped by translation table entries that have consistent values for the Contiguous bit, but have the OA, attributes, or permissions misprogrammed, that TLB lookup is permitted to produce an OA, access permissions, and memory attributes that are consistent with any one of the programmed translation table values.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PGVGZ</sub>  
<div id="pgvgz">

The Contiguous bit is present only in valid Block and Page translation table descriptors, and therefore neither of the following configurations are considered as misprogramming of the Contiguous bit:

- A contiguous range of descriptors that are each either invalid, or valid with Contiguous set to 1.

- A contiguous range of descriptors that are each either invalid, or valid with Contiguous set to 0.

</div>

</div>

###### D8.7.1.2 Architectural guarantees when the Contiguous bit is misprogrammed

<div class="documents-inline-definition-list">

R <sub>MWFWF</sub>  
<div id="mwfwf">

If the Contiguous bit is misprogrammed, then the architecture guarantees all of the following:

- If physical memory regions are inaccessible through translation tables programmed at EL1 when the Contiguous bit is not misprogrammed, then they remain inaccessible to software executing at EL1 or EL0.

- If memory attributes and permissions are unattainable through translation tables programmed at EL1 when the Contiguous bit is not misprogrammed, then they remain unattainable to software executing at EL1 or EL0.

- Software executing in Non-secure state cannot access Secure, Realm, or Root physical memory.

- Software executing in Secure state cannot access Realm or Root physical memory.

- Software executing in Realm state cannot access Secure or Root physical memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFDVL</sub>  
<div id="xfdvl">

The PE is required to generate an Address Size fault on accesses to addresses above the configured OA size, even in the case where the Contiguous bit is used to mark a set of Block descriptors as contiguous, such that the OA region translated by that contiguous set of descriptors exceeds the configured OA size.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JHQPP</sub>  
<div id="jhqpp">

An implementation is permitted to ignore the Contiguous bit and treat it as 0 to ensure that OA range checking is done.

</div>

</div>

###### D8.7.1.3 Implementation options when the Contiguous bit is misprogrammed

<div class="documents-inline-definition-list">

I <sub>HQWXX</sub>  
<div id="hqwxx">

If software does all of the following, it is considered a programming error:

- The Contiguous bit is used to mark a set of translation table entries as contiguous.

- The address range translated by the set of translation table entries is larger than the IA size configured for the translation stage as determined by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.T*n*SZ field.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WMNPV</sub>  
<div id="wmnpv">

If the Contiguous bit is used to mark a set of translation table entries as contiguous and if the address range translated by the translation table entries is larger than the IA size supported by the translation stage, as defined by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.T*n*SZ field, then an implementation is permitted, but not required to, do one or more of the following:

- Generate a Translation fault.

- When all of the following apply, an implementation is permitted to not generate a Translation fault:

  - A translation table entry within a contiguous set of translation table entries is accessed.

  - The translation table entry is valid.

</div>

</div>
