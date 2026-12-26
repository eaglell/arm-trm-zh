##### ​D9.6.5 GPI field encoding in GPT
descriptors

##### D9.6.5 GPI field encoding in GPT descriptors

<div class="documents-inline-definition-list">

R <sub>GYQGW</sub>  
<div id="gyqgw">

The following table describes the GPI field encoding:

<div>

<table>
<thead>
<tr class="header">
<th>Value</th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b0000</code></td>
<td>No accesses permitted.</td>
</tr>
<tr class="even">
<td><code>0b0100</code></td>
<td><p>Accesses permitted to System Agent PA space only.</p>
<p>This encoding is reserved if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.SA is 0.</p></td>
</tr>
<tr class="odd">
<td><code>0b0101</code></td>
<td><p>Accesses permitted to Non-secure Protected PA space only.</p>
<p>This encoding is reserved if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.NSP is 0.</p></td>
</tr>
<tr class="even">
<td><code>0b0110</code></td>
<td><p>No accesses permitted.</p>
<p>This encoding is reserved if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.NA6 is 0.</p></td>
</tr>
<tr class="odd">
<td><code>0b0111</code></td>
<td><p>No accesses permitted.</p>
<p>This encoding is reserved if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.NA7 is 0.</p></td>
</tr>
<tr class="even">
<td><code>0b1000</code></td>
<td><p>Accesses permitted to Secure PA space only.</p>
<p>This encoding is reserved if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is not implemented.</p></td>
</tr>
<tr class="odd">
<td><code>0b1001</code></td>
<td>Accesses permitted to Non-secure PA space only</td>
</tr>
<tr class="even">
<td><code>0b1010</code></td>
<td>Accesses permitted to Root PA space only</td>
</tr>
<tr class="odd">
<td><code>0b1011</code></td>
<td>Accesses permitted to Realm PA space only</td>
</tr>
<tr class="even">
<td><code>0b1101</code></td>
<td><p>Accesses permitted to Non-secure PA space only, by Non-secure or Root Security states.</p>
<p>This encoding is reserved if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.NSO is 0.</p></td>
</tr>
<tr class="odd">
<td><code>0b1111</code></td>
<td>All accesses permitted</td>
</tr>
<tr class="even">
<td>Otherwise</td>
<td>Reserved</td>
</tr>
</tbody>
</table>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XKBXW</sub>  
<div id="xkbxw">

Since a PE is not permitted to access memory within the NSP or the SA PA spaces, GPI encodings `0b0100` to `0b0111` are effectively “No access” for PEs. These encodings are specified in the PE to allow it to distinguish between valid table entries with known encodings and invalid table entries that contain reserved encodings.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YDVBY</sub>  
<div id="ydvby">

The GPI encoding *All accesses permitted* might be used for mapping peripherals that perform register banking based on the PA space of an access.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LJQWQ</sub>  
<div id="ljqwq">

The `0b1101` GPI field encoding extends the GPC to distinguish between different Security states when checking access to the Non-secure PA space.

</div>

</div>
