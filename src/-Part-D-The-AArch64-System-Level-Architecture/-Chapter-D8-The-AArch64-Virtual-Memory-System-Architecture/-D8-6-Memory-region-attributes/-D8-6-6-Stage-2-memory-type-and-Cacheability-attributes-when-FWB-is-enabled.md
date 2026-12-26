##### ​D8.6.6 Stage 2 memory type and Cacheability
attributes when FWB is enabled

##### D8.6.6 Stage 2 memory type and Cacheability attributes when FWB is enabled

<div class="documents-inline-definition-list">

R <sub>LNQJQ</sub>  
<div id="lnqjq">

All statements in this section and subsections require that the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZNGNK</sub>  
<div id="zngnk">

For stage 2 translations, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is not implemented, then <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb">FEAT_S2FWB</a> has all of the following effects on the MemAttr\[3:2\] bits:

- MemAttr\[3\] is <span class="small">RES0</span>.

- The value of MemAttr\[2\] determines the interpretation of the MemAttr\[1:0\] bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NQDNZ</sub>  
<div id="nqdnz">

For stage 2 translations, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is implemented, then MemAttr\[3\] is not <span class="small">RES0</span> and all bits of MemAttr\[3:0\] determine the memory region type and Cacheability attributes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JXGKQ</sub>  
<div id="jxgkq">

For stage 2 translations, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is implemented, then all of the following values of MemAttr\[3:2\] apply:

- `0b10` is Reserved.

- All other values determine the interpretation of the MemAttr\[1:0\] bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VRJSW</sub>  
<div id="vrjsw">

For stage 2 translations, if MemAttr\[2\] is 0, or if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is implemented and MemAttr\[3:2\] is `0b00`, then the MemAttr\[1:0\] bits define Device memory attributes as shown in the following table:

<div>

| Stage 2 MemAttr\[1:0\] | Device Memory Attribute |
|------------------------|-------------------------|
| 00                     | Device-nGnRnE           |
| 01                     | Device-nGnRE            |
| 10                     | Device-nGRE             |
| 11                     | Device-GRE              |

Table D8-100 Stage 2 MemAttr\[1:0\] encoding when MemAttr\[2\] is 0, FWB enabled

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RHWZM</sub>  
<div id="rhwzm">

For stage 2 translations, the MemAttr\[1:0\] bits affect the memory type and Cacheability as shown in the following table:

<div>

| Stage 2 MemAttr\[3:2\] | Stage 1 memory type and Cacheability attribute | Stage 2 MemAttr\[1:0\] | Resultant memory type and Cacheability attribute |
|------------------------|------------------------------------------------|------------------------|--------------------------------------------------|
| 01                     | Device\<attr\>                                 | 01                     | Device\<attr\>                                   |
| 01                     | Normal Non-cacheable                           | 01                     | Normal Non-cacheable                             |
| 01                     | Normal Write-Through                           | 01                     | Normal Non-cacheable                             |
| 01                     | Normal Write-Back                              | 01                     | Normal Non-cacheable                             |
| 01                     | Normal Write-Back, Tagged                      | 01                     | Normal Non-cacheable                             |
| 01                     | Normal Write-Back, Tagged                      | 1x                     | Normal Write-Back, Tagged                        |
| 11                     | \-                                             | 01                     | Reserved                                         |
| 11                     | Normal Write-Back, Tagged                      | 1x                     | Normal Write-Back, Tagged, NoTagAccess           |
| x1                     | \-                                             | 00                     | Reserved                                         |
| x1                     | Device\<attr\>                                 | 10                     | Normal Write-Back                                |
| x1                     | Normal Non-cacheable                           | 10                     | Normal Write-Back                                |
| x1                     | Normal Write-Through                           | 10                     | Normal Write-Back                                |
| x1                     | Device\<attr\>                                 | 11                     | Device\<attr\>                                   |
| x1                     | Normal Non-cacheable                           | 11                     | Normal Non-cacheable                             |
| x1                     | Normal Write-Through                           | 11                     | Normal Write-Through                             |
| x1                     | Normal Write-Back                              | 1x                     | Normal Write-Back                                |

Table D8-101 Stage 2 MemAttr\[1:0\] encoding, FWB enabled

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GSDKZ</sub>  
<div id="gsdkz">

If MemAttr\[1:0\] bits define Device memory attributes, then stage 2 Device memory attributes are combined with stage 1 memory attributes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>THYXB</sub>  
<div id="thyxb">

If the stage 1 translation specifies a cacheable memory type, then the stage 1 cache allocation hint is applied to the final cache allocation hint where the final memory type is cacheable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TBQKG</sub>  
<div id="tbqkg">

If the stage 1 translation does not specify a cacheable memory type, then if the final memory type is cacheable, it is treated as Read-Allocate, Write-Allocate, Non-Transient.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RMTWN</sub>  
<div id="rmtwn">

If the stage 1 translation specifies a Device memory type, and the stage 2 descriptor MemAttr\[2:0\] field is `0b110`, then all of the following apply:

- If an atomic memory access occurs, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether it is supported in the same way as accesses to memory locations with a resultant Device memory type.

- If an exclusive access occurs, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether it is supported in the same way as accesses to memory locations with a resultant Device memory type.

- If a misaligned access occurs, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the resultant stage 1 memory type generates a stage 1 Alignment fault.

- For a `DC ZVA`, `DC GZVA`, or `DC GVA` instruction, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the resultant stage 1 memory type generates a stage 1 Alignment fault.

- If the translation applies to any Active element of an SVE Non-fault vector load instruction, or to an Active element that is not the First active element of an SVE First-fault vector load instruction, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the element access is performed, or is suppressed and reported in the FFR.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RRDBK</sub>  
<div id="rrdbk">

The architecture requires that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1">CLIDR_EL1</a>.{LoUU, LoIUS} are {0, 0} so that no data cache levels need to be cleaned to manage coherency with instruction fetches.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DPDXS</sub>  
<div id="dpdxs">

If the stage 1 translation specifies a Normal memory type with Cacheability other than Write-Back Cacheable, and the stage 2 descriptor MemAttr\[2:0\] field is `0b110`, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether accesses generated by the following instruction types follow the alignment requirements in the same way as accesses to a Normal memory type with Cacheability other than Write-Back Cacheable:

- Load-Exclusive, Store-Exclusive and Atomic instructions.

- Non-atomic Load-Acquire/Store-Release instructions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LJRWR</sub>  
<div id="ljrwr">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier">XS attribute modifier</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj">Alignment of data accesses</a>.

</div>

</div>
