##### ​D8.6.5 Stage 2 memory type and Cacheability
attributes when FWB is disabled

##### D8.6.5 Stage 2 memory type and Cacheability attributes when FWB is disabled

<div class="documents-inline-definition-list">

R <sub>MFDHF</sub>  
<div id="mfdhf">

All statements in this section and subsections require that the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QPHXK</sub>  
<div id="qphxk">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0, then the stage 1 and stage 2 memory type and Cacheability attributes are combined.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HMNDG</sub>  
<div id="hmndg">

For stage 2 translations, the MemAttr\[3:0\] field in a Block descriptor and Page descriptor encodes the memory type and Cacheability of the memory region addressed by the descriptor OA, as shown in the following table:

<div>

<table>
<caption>Table D8-96 Stage 2 MemAttr[3:0] encoding</caption>
<thead>
<tr class="header">
<th>MemAttr[3:0]</th>
<th>Memory type</th>
<th>Cacheability</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0000</code></td>
<td>Device-nGnRnE</td>
<td>Not applicable</td>
<td>-</td>
</tr>
<tr class="even">
<td><code>0001</code></td>
<td>Device-nGnRE</td>
<td>Not applicable</td>
<td>-</td>
</tr>
<tr class="odd">
<td><code>0010</code></td>
<td>Device-nGRE</td>
<td>Not applicable</td>
<td>-</td>
</tr>
<tr class="even">
<td><code>0011</code></td>
<td>Device-GRE</td>
<td>Not applicable</td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2"><code>0100</code></td>
<td><p>Normal</p>
<p>NoTagAccess</p></td>
<td><p>Outer Write-Back Cacheable</p>
<p>Inner Write-Back Cacheable</p></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is implemented</td>
</tr>
<tr class="even">
<td>Reserved</td>
<td>Reserved, <span class="small">CONSTRAINED UNPREDICTABLE</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is not implemented</td>
</tr>
<tr class="odd">
<td><code>0101</code></td>
<td>Normal</td>
<td><p>Outer Non-cacheable</p>
<p>Inner Non-cacheable</p></td>
<td>-</td>
</tr>
<tr class="even">
<td><code>0110</code></td>
<td>Normal</td>
<td><p>Outer Non-cacheable</p>
<p>Inner Write-Through Cacheable</p></td>
<td>-</td>
</tr>
<tr class="odd">
<td><code>0111</code></td>
<td>Normal</td>
<td><p>Outer Non-cacheable</p>
<p>Inner Write-Back Cacheable</p></td>
<td>-</td>
</tr>
<tr class="even">
<td><code>1000</code></td>
<td>Reserved</td>
<td>Reserved, <span class="small">CONSTRAINED UNPREDICTABLE</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td><code>1001</code></td>
<td>Normal</td>
<td><p>Outer Write-Through Cacheable</p>
<p>Inner Non-cacheable</p></td>
<td>-</td>
</tr>
<tr class="even">
<td><code>1010</code></td>
<td>Normal</td>
<td><p>Outer Write-Through Cacheable</p>
<p>Inner Write-Through Cacheable</p></td>
<td>-</td>
</tr>
<tr class="odd">
<td><code>1011</code></td>
<td>Normal</td>
<td><p>Outer Write-Through Cacheable</p>
<p>Inner Write-Back Cacheable</p></td>
<td>-</td>
</tr>
<tr class="even">
<td><code>1100</code></td>
<td>Normal</td>
<td>Reserved, <span class="small">CONSTRAINED UNPREDICTABLE</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td><code>1101</code></td>
<td>Normal</td>
<td><p>Outer Write-Back Cacheable</p>
<p>Inner Non-cacheable</p></td>
<td>-</td>
</tr>
<tr class="even">
<td><code>1110</code></td>
<td>Normal</td>
<td><p>Outer Write-Back Cacheable</p>
<p>Inner Write-Through Cacheable</p></td>
<td>-</td>
</tr>
<tr class="odd">
<td><code>1111</code></td>
<td>Normal</td>
<td><p>Outer Write-Back Cacheable</p>
<p>Inner Write-Back Cacheable</p></td>
<td>-</td>
</tr>
</tbody>
</table>

Table D8-96 Stage 2 MemAttr\[3:0\] encoding

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LJCRP</sub>  
<div id="ljcrp">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_combining_stage_1_and_stage_2_memory_type_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_combining_stage_1_and_stage_2_memory_type_attributes">Combining stage 1 and stage 2 memory type attributes</a>.

</div>

</div>

###### D8.6.5.1 Combining stage 1 and stage 2 memory type attributes

<div class="documents-inline-definition-list">

R <sub>TNHFM</sub>  
<div id="tnhfm">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0, then the stage 1 and stage 2 memory type attributes are combined as shown in the following table:

<div>

| Rule                                                                   | If either translation stage assigns: | Resultant memory type is:     |
|------------------------------------------------------------------------|--------------------------------------|-------------------------------|
| Device has precedence over Normal                                      | Any Device memory type               | Any Device memory type        |
| Non-Gathering has precedence over Gathering                            | A Device-nGxx memory type            | A Device-nGxx memory type     |
| Non-Reordering has precedence over Reordering                          | A Device-nGnRx memory type           | A Device-nGnRx memory type    |
| No Early write acknowledge has precedence over Early write acknowledge | The Device-nGnRnE memory type        | The Device-nGnRnE memory type |

Table D8-97 Combining stage 1 and stage 2 memory type attributes

</div>

</div>

</div>

###### D8.6.5.2 Combining stage 1 and stage 2 Cacheability attributes for Normal memory

<div class="documents-inline-definition-list">

R <sub>GQFSF</sub>  
<div id="gqfsf">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0, then the stage 1 and stage 2 Inner Cacheability and Outer Cacheability attributes are combined as shown in the following table:

<div>

| Assignment in stage 1   | Assignment in stage 2   | Resultant Cacheability  |
|-------------------------|-------------------------|-------------------------|
| Non-cacheable           | Any                     | Non-cacheable           |
| Any                     | Non-cacheable           | Non-cacheable           |
| Write-Through Cacheable | Write-Through Cacheable | Write-Through Cacheable |
| Write-Through Cacheable | Write-Back Cacheable    | Write-Through Cacheable |
| Write-Back Cacheable    | Write-Through Cacheable | Write-Through Cacheable |
| Write-Back Cacheable    | Write-Back Cacheable    | Write-Back Cacheable    |

Table D8-98 Combining stage 1 and stage 2 Cacheability attributes for Normal memory

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MCQKW</sub>  
<div id="mcqkw">

For stage 2 translations, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0 and the stage 2 MemAttr\[3:0\] field is `0b1111`, then the combined memory type and Cacheability attributes are the output memory type and Cacheability attributes from stage 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JSXRX</sub>  
<div id="jsxrx">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_perm">FEAT_MTE_PERM</a> is implemented, the stage 2 NoTagAccess attribute is determined by the following:

- If the stage 1 memory type is not Tagged, the stage 2 NoTagAccess attribute is ignored.
- If the stage 1 memory type is Tagged, the stage 1 and stage 2 attributes are combined as shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#tbl_cacjbiddg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#tbl_cacjbiddg6">Table D8-99</a>:

<div>

<table id="tbl_cacjbiddg6">
<caption>Table D8-99 Combined stage 1 and stage 2 attributes if FEAT_MTE_PERM is implemented</caption>
<thead>
<tr class="header">
<th><p>Stage 1 memory type</p>
<p>and Cacheability attribute</p></th>
<th><p>Stage 2 memory type</p>
<p>and Cacheability attribute</p></th>
<th><p>Resultant memory type</p>
<p>and Cacheability attribute</p></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Normal Write-Back, Tagged</td>
<td>Normal Write-Back</td>
<td>Normal Write-Back, Tagged</td>
</tr>
<tr class="even">
<td>Normal Write-Back, Tagged</td>
<td>Normal Write-back, NoTagAccess</td>
<td>Normal Write-back, Tagged, NoTagAccess</td>
</tr>
</tbody>
</table>

Table D8-99 Combined stage 1 and stage 2 attributes if FEAT_MTE_PERM is implemented

</div>

</div>

</div>
