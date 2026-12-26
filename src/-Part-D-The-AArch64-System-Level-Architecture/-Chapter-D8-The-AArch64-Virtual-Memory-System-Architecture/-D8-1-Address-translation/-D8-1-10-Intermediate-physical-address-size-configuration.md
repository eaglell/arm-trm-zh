##### ​D8.1.10 Intermediate physical address size
configuration

##### D8.1.10 Intermediate physical address size configuration

<div class="documents-inline-definition-list">

R <sub>SCJMS</sub>  
<div id="scjms">

When a stage 2 translation occurs, the configured IPA size is specified by one of the following T0SZ values:

- If the IPA is in Non-secure or Realm address space, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ

- If the IPA is in Secure address space, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.T0SZ

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TDJSG</sub>  
<div id="tdjsg">

The implemented PA size constrains all of the following:

- The effective minimum T0SZ value, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.T0SZ, used to specify the configured IPA size.

- The stage 2 initial lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DRRZZ</sub>  
<div id="drrzz">

When all of the following apply, the stage 2 translation IPA size check generates a stage 2 level 0 Translation fault:

- Stage 2 translation is enabled.

- The input address to stage 2 translation, whether or not stage 1 translation is enabled, is larger than the IA size configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.T0SZ, as appropriate for the IPA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DTLMN</sub>  
<div id="dtlmn">

When a stage 2 translation occurs, the effective minimum value of T0SZ is determined by the implemented PA size as shown in the following table:

<table id="tbl_mdtbl_effective_minimum_t0sz_size">
<caption>Table D8-8 Determining the effective minimum T0SZ value for stage 2 translations</caption>
<thead>
<tr class="header">
<th>Implemented PA size</th>
<th>Effective minimum T0SZ value</th>
<th>Applies when</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>32 bits</td>
<td>32</td>
<td>EL1 is using AArch64</td>
</tr>
<tr class="even">
<td>32 bits</td>
<td>24</td>
<td>EL1 is using AArch32</td>
</tr>
<tr class="odd">
<td>36 bits</td>
<td>28</td>
<td>EL1 is using AArch64</td>
</tr>
<tr class="even">
<td>36 bits</td>
<td>24</td>
<td>EL1 is using AArch32</td>
</tr>
<tr class="odd">
<td>40 bits</td>
<td>24</td>
<td></td>
</tr>
<tr class="even">
<td>42 bits</td>
<td>22</td>
<td></td>
</tr>
<tr class="odd">
<td>44 bits</td>
<td>20</td>
<td></td>
</tr>
<tr class="even">
<td>48 bits</td>
<td>16</td>
<td></td>
</tr>
<tr class="odd">
<td>52 bits</td>
<td>16</td>
<td>Stage 2 is using VMSAv8-64 translation system with 4KB or 16KB granules and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 0</td>
</tr>
<tr class="even">
<td>52 bits</td>
<td>12</td>
<td><p>Any of the following apply:</p>
<ul>
<li><p>Stage 2 is using VMSAv9-128 translation system</p></li>
<li><p>Stage 2 is using VMSAv8-64 translation system with 64KB granule</p></li>
<li><p>Stage 2 is using VMSAv8-64 translation system with 4KB or 16KB granules and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1</p></li>
</ul></td>
</tr>
<tr class="odd">
<td>56 bits</td>
<td>16</td>
<td>Stage 2 is using VMSAv8-64 translation system with 4KB or 16KB granules and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 0</td>
</tr>
<tr class="even">
<td>56 bits</td>
<td>12</td>
<td><p>Any of the following apply:</p>
<ul>
<li><p>Stage 2 is using VMSAv8-64 translation system with 64KB granule.</p></li>
<li><p>Stage 2 is using VMSAv8-64 translation system with 4KB or 16KB granules and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1</p></li>
</ul></td>
</tr>
<tr class="odd">
<td>56 bits</td>
<td>8</td>
<td>Stage 2 is using VMSAv9-128 translation system</td>
</tr>
</tbody>
</table>

Table D8-8 Determining the effective minimum T0SZ value for stage 2 translations

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRKBC</sub>  
<div id="srkbc">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#tbl_cachcdega4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-10-Intermediate-physical-address-size-configuration?lang=en#tbl_cachcdega4">Table D8-9</a> shows the permitted initial stage 2 lookup levels for each of the effective minimum T0SZ values. For the 4KB granule, an initial lookup level of 3 is only supported if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_ttst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_ttst">FEAT_TTST</a> is implemented and the PE is executing in AArch64 state.

|   Effective minimum T0SZ value | Valid initial lookup levels |                |              |
|--------------------------------|-----------------------------|----------------|--------------|
|                                | 4KB granule                 | 16KB granule   | 64KB granule |
| 32                             | 3, 2, 1                     | 3, 2           | 3, 2         |
| 28                             | 3, 2, 1                     | 3, 2           | 3, 2         |
| 24                             | 3, 2, 1                     | 3, 2           | 3, 2         |
| 22                             | 3, 2, 1                     | 3, 2, 1        | 3, 2         |
| 20                             | 3, 2, 1, 0                  | 3, 2, 1        | 3, 2, 1      |
| 16                             | 3, 2, 1, 0                  | 3, 2, 1        | 3, 2, 1      |
| 12                             | 3, 2, 1, 0, -1              | 3, 2, 1, 0     | 3, 2, 1      |
| 8                              | 3, 2, 1, 0, -1, -2          | 3, 2, 1, 0, -1 | 3, 2, 1, 0   |

Table D8-9 Implications of the effective minimum T0SZ value on the initial stage 2 lookup level

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 4KB translation granule</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 16KB translation granule</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 64KB translation granule</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7">Translation using the VMSAv9-128 translation system</a>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MWXYY</sub>  
<div id="mwxyy">

For a stage 2 address translation, if the value of T0SZ is smaller than the effective minimum value, then one of the following applies:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a>, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128">FEAT_D128</a> is implemented, then a stage 2 level 0 Translation fault is generated.

- Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> which of the following behaviors occurs:

  - For all purposes other than reading back the value of the field, the implementation treats the T0SZ field as having the effective minimum value.

  - The implementation generates a stage 2 level 0 Translation fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZZJJF</sub>  
<div id="zzjjf">

If the T0SZ field is programmed to a value smaller than the effective minimum value, then a larger address range cannot be supported because an Address size fault is generated due to one of the following reasons:

- For a VMSAv8-64 stage 1 translation, the stage 1 OA is larger than the PA size.
- For a VMSAv8-32 stage 1 translation, the stage 1 OA is larger than 40 bits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NLYLM</sub>  
<div id="nlylm">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-6-Implemented-physical-address-size?lang=en#mdsec_implemented_physical_address_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-6-Implemented-physical-address-size?lang=en#mdsec_implemented_physical_address_size">Implemented physical address size</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-1-Translation-table-walk?lang=en#mdsec_translation_table_walk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-1-Translation-table-walk?lang=en#mdsec_translation_table_walk">Translation table walk</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#mdsec_memory_aborts" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#mdsec_memory_aborts">Memory aborts</a>.

</div>

</div>
