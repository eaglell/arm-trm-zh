##### ​D8.3.2 VMSAv9-128 descriptor
formats

##### D8.3.2 VMSAv9-128 descriptor formats

###### D8.3.2.1 VMSAv9-128 Table descriptor format

<div class="documents-inline-definition-list">

I <sub>BCKNF</sub>  
<div id="bcknf">

For stage 1 translations, the following figure shows the format of the VMSAv9-128 Table descriptor.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-18 Stage 1 VMSAv9-128 Table descriptor</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4a9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4a9" alt="Stage 1 VMSAv9-128 Table descriptor" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHFQV</sub>  
<div id="fhfqv">

For stage 1 translations, the following table defines the fields in the VMSAv9-128 Table descriptor. In this table, NLTA is the next level table address.

<div>

<table>
<caption>Table D8-56 Stage 1 VMSAv9-128 Table descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">[127]</td>
<td><span class="small">RES0</span></td>
<td>The Security state is not Secure state.</td>
</tr>
<tr class="even">
<td>NSTable</td>
<td><p>Secure state.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_hierarchical_control_of_secure_or_non_secure_memory_accesses" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-6-Controlling-memory-access-Security-state?lang=en#mdsec_hierarchical_control_of_secure_or_non_secure_memory_accesses">Hierarchical control of Secure or Non-secure memory accesses</a>.</p></td>
</tr>
<tr class="odd">
<td>[126:125]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[124:121]</td>
<td><span class="small">RES0</span></td>
<td>Stage 1 Overlay permissions disabled.</td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td>Stage 1 Overlay permissions enabled. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_overlay_permissions">Stage 1 Overlay permissions</a>.</td>
</tr>
<tr class="even">
<td>[120:119]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[118:115]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[114]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is not implemented.</td>
</tr>
<tr class="odd">
<td>Protected</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute">Stage 1 Protected Attribute</a>.</p></td>
</tr>
<tr class="even">
<td>[113]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[112]</td>
<td>Disable contiguous bit (DisCH)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.</p></td>
</tr>
<tr class="even">
<td>[111]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[110:109]</td>
<td>Skip level (SKL)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7">Translation using the VMSAv9-128 translation system</a>, and to determine the descriptor type, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6">Table D8-49</a>.</p></td>
</tr>
<tr class="even">
<td>[108:101]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[100:91]</td>
<td>Software usage</td>
<td>-</td>
</tr>
<tr class="even">
<td>[90:56]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="3">[55:12]</td>
<td>NLTA[55:12]</td>
<td>4KB translation granule.</td>
</tr>
<tr class="even">
<td>NLTA[55:14]</td>
<td><p>16KB translation granule.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>NLTA[55:16]</td>
<td><p>64KB translation granule.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td rowspan="2">[11]</td>
<td><span class="small">RES0</span></td>
<td>The translation regime supports a single privilege level and the Security state is not Root state.</td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td>The translation regime supports two privilege levels or the Security state is Root state.</td>
</tr>
<tr class="even">
<td rowspan="2">[10]</td>
<td><span class="small">IGNORED</span></td>
<td>Hardware managed Table descriptor Access flag is not enabled.</td>
</tr>
<tr class="odd">
<td>Access flag (AF)</td>
<td><p>Hardware managed Table descriptor Access flag is enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5">Hardware management of the Table descriptor Access Flag</a>.</p></td>
</tr>
<tr class="even">
<td>[9:7]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2">[6]</td>
<td><span class="small">RES0</span></td>
<td>SKL is <code>0b00</code>.</td>
</tr>
<tr class="even">
<td>nT</td>
<td><p>SKL is not <code>0b00</code>.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry">Table and Block entry</a>.</p></td>
</tr>
<tr class="odd">
<td>[5:2]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[1]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-56 Stage 1 VMSAv9-128 Table descriptor fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TKQXW</sub>  
<div id="tkqxw">

For stage 2 translations, the following figure shows the format of the VMSAv9-128 Table descriptor.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-19 Stage 2 VMSAv9-128 Table descriptor</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a291?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a291" alt="Stage 2 VMSAv9-128 Table descriptor" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MYLYC</sub>  
<div id="mylyc">

For stage 2 translations, the following table defines the fields in the VMSAv9-128 Table descriptor. In this table, NLTA is the next level table address.

<div>

<table>
<caption>Table D8-57 Stage 2 VMSAv9-128 Table descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">[127]</td>
<td><span class="small">IGNORED</span></td>
<td>Realm EL1&amp;0 translation regime.</td>
</tr>
<tr class="even">
<td><span class="small">RES0</span></td>
<td>Translation regime is not the Realm EL1&amp;0 translation regime.</td>
</tr>
<tr class="odd">
<td>[126:125]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[124:121]</td>
<td><span class="small">RES0</span></td>
<td>Stage 2 Overlay permissions disabled.</td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td><p>Stage 2 Overlay permissions enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions">Stage 2 Overlay permissions</a>.</p></td>
</tr>
<tr class="even">
<td>[120:119]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[118:115]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[114]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is not implemented.</td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is implemented.</td>
</tr>
<tr class="even">
<td>[113:112]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[111]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[110:109]</td>
<td>Skip level (SKL)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7">Translation using the VMSAv9-128 translation system</a>, and to determine the descriptor type, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6">Table D8-49</a>.</p></td>
</tr>
<tr class="odd">
<td>[108:101]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[100:91]</td>
<td>Software usage</td>
<td>-</td>
</tr>
<tr class="odd">
<td>[90:56]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="3">[55:12]</td>
<td>NLTA[55:12]</td>
<td>4KB translation granule.</td>
</tr>
<tr class="odd">
<td>NLTA[55:14]</td>
<td><p>16KB translation granule.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>NLTA[55:16]</td>
<td><p>64KB translation granule.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>[11]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[10]</td>
<td><span class="small">IGNORED</span></td>
<td>Hardware managed Table descriptor Access flag is not enabled.</td>
</tr>
<tr class="odd">
<td>Access flag (AF)</td>
<td><p>Hardware managed Table descriptor Access flag is enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#cacbiegje5">Hardware management of the Table descriptor Access Flag</a>.</p></td>
</tr>
<tr class="even">
<td>[9:7]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2">[6]</td>
<td><span class="small">RES0</span></td>
<td>SKL is <code>0b00</code>.</td>
</tr>
<tr class="even">
<td>nT</td>
<td><p>SKL is not <code>0b00</code>.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry">Block translation entry</a>.</p></td>
</tr>
<tr class="odd">
<td>[5:2]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[1]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-57 Stage 2 VMSAv9-128 Table descriptor fields

</div>

</div>

</div>

###### D8.3.2.2 VMSAv9-128 Block descriptor and Page descriptor formats

<div class="documents-inline-definition-list">

I <sub>YCWMS</sub>  
<div id="ycwms">

For stage 1 translations, the following figure shows the format of the VMSAv9-128 Block and Page descriptor.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-20 Stage 1 VMSAv9-128 Block and Page descriptor</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a335?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a335" alt="Stage 1 VMSAv9-128 Block and Page descriptor" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FPNKM</sub>  
<div id="fpnkm">

For stage 1 translations, the following table defines the fields in the VMSAv9-128 Block and Page descriptor. In this table, OAB is the OA base that is appended to the IA supplied to the translation stage to produce the final OA supplied by the translation stage.

<div>

<table>
<caption>Table D8-58 Stage 1 VMSAv9-128 Block and Page descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">[127]</td>
<td><span class="small">RES0</span></td>
<td>The access is from Non-secure state, or from Realm state using the EL1&amp;0 translation regime.</td>
</tr>
<tr class="even">
<td>NS</td>
<td>The access is from Secure state, from Realm state using the EL2 or EL2&amp;0 translation regimes, or from Root state.</td>
</tr>
<tr class="odd">
<td>[126:125]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[124:121]</td>
<td><span class="small">RES0</span></td>
<td>Stage 1 Overlay permissions disabled.</td>
</tr>
<tr class="odd">
<td>POIndex[3:0]</td>
<td><p>Stage 1 Overlay permissions enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_overlay_permissions">Stage 1 Overlay permissions</a>.</p></td>
</tr>
<tr class="even">
<td>[120:119]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[118:115]</td>
<td>PIIndex[3:0]</td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[114]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is not implemented.</td>
</tr>
<tr class="odd">
<td>Protected</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_stage_1_protected_attribute">Stage 1 Protected Attribute</a>.</p></td>
</tr>
<tr class="even">
<td>[113]</td>
<td>Guarded Page (GP)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_btype" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_btype">PSTATE.BTYPE</a>.</p></td>
</tr>
<tr class="odd">
<td>[112]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[111]</td>
<td>Contiguous</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.</p></td>
</tr>
<tr class="odd">
<td>[110:109]</td>
<td>Skip level (SKL)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7">Translation using the VMSAv9-128 translation system</a>, and to determine the descriptor type, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6">Table D8-49</a>.</p></td>
</tr>
<tr class="even">
<td>[108:101]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[100:91]</td>
<td>Software usage</td>
<td>-</td>
</tr>
<tr class="even">
<td>[90:56]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="3">[55:12]</td>
<td>OAB[55:12]</td>
<td>4KB translation granule.</td>
</tr>
<tr class="even">
<td>OAB[55:14]</td>
<td><p>16KB translation granule.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>OAB[55:16]</td>
<td><p>64KB translation granule.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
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
<td>[9:8]</td>
<td>Shareability (SH[1:0])</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-2-Stage-1-Shareability-attributes?lang=en#mdsec_stage_1_shareability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-2-Stage-1-Shareability-attributes?lang=en#mdsec_stage_1_shareability_attributes">Stage 1 Shareability attributes</a>.</p></td>
</tr>
<tr class="even">
<td>[7]</td>
<td>nDirty</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state">The dirty state</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[6]</td>
<td><span class="small">RES0</span></td>
<td>SKL is <code>0b00</code>.</td>
</tr>
<tr class="even">
<td>nT</td>
<td><p>SKL is not <code>0b00</code>.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry">Block translation entry</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[5]</td>
<td><span class="small">IGNORED</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie">FEAT_AIE</a> is not implemented or not enabled.</td>
</tr>
<tr class="even">
<td>AttrIndx[3]</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_aie">FEAT_AIE</a> is implemented and enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes">Stage 1 memory type and Cacheability attributes</a>.</p></td>
</tr>
<tr class="odd">
<td>[4:2]</td>
<td>AttrIndx[2:0]</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-1-Stage-1-memory-type-and-Cacheability-attributes?lang=en#mdsec_stage_1_memory_type_and_cacheability_attributes">Stage 1 memory type and Cacheability attributes</a>.</p></td>
</tr>
<tr class="even">
<td>[1]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[0]</td>
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-58 Stage 1 VMSAv9-128 Block and Page descriptor fields

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LFZDC</sub>  
<div id="lfzdc">

For stage 2 translations, the following figure shows the format of the VMSAv9-128 Block and Page descriptor. In this table, OAB is the OA base that is appended to the IA supplied to the translation stage to produce the final OA supplied by the translation stage.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D8-21 Stage 2 VMSAv9-128 Block and Page descriptor</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ace2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ace2" alt="Stage 2 VMSAv9-128 Block and Page descriptor" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NQYBF</sub>  
<div id="nqybf">

For stage 2 translations, the following table defines the fields in the VMSAv9-128 Block and Page descriptors:

<div>

<table>
<caption>Table D8-59 Stage 2 VMSAv9-128 Block and Page descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">[127]</td>
<td><span class="small">RES0</span></td>
<td>The access is not from the Realm EL1&amp;0 translation regime.</td>
</tr>
<tr class="even">
<td>NS</td>
<td>The access is from the Realm EL1&amp;0 translation regime.</td>
</tr>
<tr class="odd">
<td>[126:125]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[124:121]</td>
<td><span class="small">RES0</span></td>
<td>Stage 2 Overlay permissions disabled.</td>
</tr>
<tr class="odd">
<td>POIndex[3:0]</td>
<td><p>Stage 2 Overlay permissions enabled.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-2-Stage-2-permissions?lang=en#mdsec_stage_2_overlay_permissions">Stage 2 Overlay permissions</a>.</p></td>
</tr>
<tr class="even">
<td>[120:119]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[118:115]</td>
<td>PIIndex[3:0]</td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[114]</td>
<td><span class="small">RES0</span></td>
<td><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is not implemented.</td>
</tr>
<tr class="odd">
<td>AssuredOnly</td>
<td><p><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_assured_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_assured_translation">Assured translation</a>.</p></td>
</tr>
<tr class="even">
<td>[113:112]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td>[111]</td>
<td>Contiguous</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.</p></td>
</tr>
<tr class="even">
<td>[110:109]</td>
<td>Skip level (SKL)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#cacjaadib7">Translation using the VMSAv9-128 translation system</a>, and to determine the descriptor type, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-3-Translation-table-descriptor-formats?lang=en#tbl_cachgbeac6">Table D8-49</a>.</p></td>
</tr>
<tr class="odd">
<td>[108:101]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td>[100:91]</td>
<td>Software usage</td>
<td>-</td>
</tr>
<tr class="odd">
<td>[90:56]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="3">[55:12]</td>
<td>OAB[55:12]</td>
<td>4KB translation granule.</td>
</tr>
<tr class="odd">
<td>OAB[55:14]</td>
<td><p>16KB translation granule.</p>
<p>Descriptor bits [13:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td>OAB[55:16]</td>
<td><p>64KB translation granule.</p>
<p>Descriptor bits [15:12] are <span class="small">RES0</span>.</p></td>
</tr>
<tr class="odd">
<td>[11]</td>
<td>FnXS</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-4-XS-attribute-modifier?lang=en#mdsec_xs_attribute_modifier">XS attribute modifier</a>.</p></td>
</tr>
<tr class="even">
<td>[10]</td>
<td>Access flag (AF)</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_the_access_flag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-1-The-Access-flag?lang=en#mdsec_the_access_flag">The Access flag</a>.</p></td>
</tr>
<tr class="odd">
<td>[9:8]</td>
<td>Shareability (SH[1:0])</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-2-Stage-1-Shareability-attributes?lang=en#mdsec_stage_1_shareability_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-2-Stage-1-Shareability-attributes?lang=en#mdsec_stage_1_shareability_attributes">Stage 1 Shareability attributes</a>.</p></td>
</tr>
<tr class="even">
<td>[7]</td>
<td>Dirty</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_the_dirty_state">The dirty state</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[6]</td>
<td><span class="small">RES0</span></td>
<td>SKL is <code>0b00</code>.</td>
</tr>
<tr class="even">
<td>nT</td>
<td><p>SKL is not <code>0b00</code>.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-3-Table-and-Block-entry?lang=en#mdsec_table_block_entry">Block translation entry</a>.</p></td>
</tr>
<tr class="odd">
<td rowspan="2">[5]</td>
<td><span class="small">RES0</span></td>
<td>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 1.</td>
</tr>
<tr class="even">
<td>MemAttr[3]</td>
<td><p>The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB is 0.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled">Stage 2 memory type and Cacheability attributes when FWB is disabled</a>.</p></td>
</tr>
<tr class="odd">
<td>[4:2]</td>
<td>MemAttr[2:0]</td>
<td><p>-</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-5-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-disabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_disabled">Stage 2 memory type and Cacheability attributes when FWB is disabled</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-6-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-enabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-6-Memory-region-attributes/-D8-6-6-Stage-2-memory-type-and-Cacheability-attributes-when-FWB-is-enabled?lang=en#mdsec_stage_2_memory_type_and_cacheability_attributes_when_feat_s2fwb_is_enabled">Stage 2 memory type and Cacheability attributes when FWB is enabled</a>.</p></td>
</tr>
<tr class="even">
<td>[1]</td>
<td><span class="small">RES0</span></td>
<td>-</td>
</tr>
<tr class="odd">
<td rowspan="2">[0]</td>
<td>Invalid descriptor</td>
<td>0.</td>
</tr>
<tr class="even">
<td>Valid descriptor</td>
<td>1.</td>
</tr>
</tbody>
</table>

Table D8-59 Stage 2 VMSAv9-128 Block and Page descriptor fields

</div>

</div>

</div>

###### D8.3.2.3 VMSAv9-128 Invalid descriptor format

<div class="documents-inline-definition-list">

R <sub>JRLVJ</sub>  
<div id="jrlvj">

For the VMSAv9-128 translation system, the following table defines the fields in the Invalid descriptor. <span class="small">IGNORED</span> fields are available for software use.

<div>

<table>
<caption>Table D8-60 VMSAv9-128 Invalid descriptor fields</caption>
<thead>
<tr class="header">
<th>Bit position</th>
<th>Field</th>
<th>Condition</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>[127:115]</td>
<td><span class="small">IGNORED</span></td>
<td>-</td>
</tr>
<tr class="even">
<td rowspan="2">[114]</td>
<td>Protected</td>
<td><p>Stage 1 and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is implemented.</p>
<p>See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_assured_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-7-Translation-Hardening-Extension?lang=en#mdsec_assured_translation">Assured translation</a>.</p></td>
</tr>
<tr class="odd">
<td><span class="small">IGNORED</span></td>
<td>Stage 2 or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is not implemented.</td>
</tr>
<tr class="even">
<td>[113:1]</td>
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

Table D8-60 VMSAv9-128 Invalid descriptor fields

</div>

</div>

</div>
