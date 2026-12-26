#### ​D21.5 Effect of the MPAM3_EL3.{SDEFLT,
FORCE_NS} controls on PE Secure state execution

#### D21.5 Effect of the MPAM3_EL3.{SDEFLT, FORCE_NS} controls on PE Secure state execution

<div class="documents-inline-definition-list">

I <sub>GSKXX</sub>  
<div id="gskxx">

The rules in this section do not apply to MPAMv2 implementations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RFBMQ</sub>  
<div id="rfbmq">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.{SDEFLT, FORCE_NS} controls only affect Secure state execution.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SHYXR</sub>  
<div id="shyxr">

In MPAMv0p1 and MPAMv1p1, if the *Secure Default* control <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.SDEFLT is implemented, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers">PARTID</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg">PMG</a> that Secure state execution produces depends on the value of that control:

| MPAM3_EL3.SDEFLT | PARTID and PMG that Secure state execution produces                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0b0`            | <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.{PARTID_D, PMG_D} or {PARTID_I, PMG_I}. This is compatible with MPAMv1p0.                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `0b1`            | The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid">Default PARTID</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>. |

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFCWV</sub>  
<div id="xfcwv">

In MPAMv0p1, the *Force Non-secure PARTID space* control <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS is implemented. If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.SDEFLT is also implemented, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces?lang=en#mpam_partid_spaces">PARTID space</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-?lang=en#mpam_partition_identifiers">PARTID</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-?lang=en#mpam_pmg">PMG</a> that Secure state execution produces are as follows:

<table>
<thead>
<tr class="header">
<th colspan="2">MPAM3_EL3 control</th>
<th rowspan="2">PARTID space, PARTID, and PMG that Secure state execution produces</th>
</tr>
<tr class="odd">
<th>SDEFLT</th>
<th>FORCE_NS</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2"><code>0b0</code></td>
<td><code>0b0</code></td>
<td><ul>
<li><p>Secure physical PARTID space.</p></li>
<li><p><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.{PARTID_D, PMG_D} or {PARTID_I, PMG_I}.</p>
<p>This is compatible with MPAMv1p0.</p></li>
</ul></td>
</tr>
<tr class="even">
<td><code>0b1</code></td>
<td><ul>
<li>Non-secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.{PARTID_D, PMG_D} or {PARTID_I, PMG_I}.</li>
</ul></td>
</tr>
<tr class="odd">
<td rowspan="2"><code>0b1</code></td>
<td><code>0b0</code></td>
<td><ul>
<li>Secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid">Default PARTID</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>.</li>
</ul></td>
</tr>
<tr class="even">
<td><code>0b1</code></td>
<td><ul>
<li>Non-secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid">Default PARTID</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>.</li>
</ul></td>
</tr>
</tbody>
</table>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MSGKT</sub>  
<div id="msgkt">

In MPAMv0p1, it is <span class="small">IMPLEMENTATION DEFINED</span> whether <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS is implemented as:

- RAO/WI, and Secure PARTIDs are not implemented.

- RW.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QJPCV</sub>  
<div id="qjpcv">

In MPAMv0p1, software can discover whether <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS is implemented as RAO/WI or RW by testing whether it is writable to zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRNQL</sub>  
<div id="trnql">

In MPAM for RME, implementation of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.FORCE_NS is not permitted and implementation of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">alternative PARTID space controls</a>, that select whether a primary or alternative PARTID space is produced, is required. The effect of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.SDEFLT if it is implemented is:

<table>
<thead>
<tr class="header">
<th>Alternative PARTID space selected?</th>
<th>MPAM3_EL3.SDEFLT</th>
<th>PARTID space, PARTID, and PMG that Secure state execution produces</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">No</td>
<td><code>0b0</code></td>
<td><ul>
<li>Secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.{PARTID_D, PMG_D} or {PARTID_I, PMG_I}.</li>
</ul>
<p>This is compatible with MPAMv1p0.</p></td>
</tr>
<tr class="even">
<td><code>0b1</code></td>
<td><ul>
<li>Secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid">Default PARTID</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>.</li>
</ul></td>
</tr>
<tr class="odd">
<td rowspan="2">Yes</td>
<td><code>0b0</code></td>
<td><ul>
<li>Non-secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.{PARTID_D, PMG_D} or {PARTID_I, PMG_I}.</li>
</ul></td>
</tr>
<tr class="even">
<td><code>0b1</code></td>
<td><ul>
<li>Non-secure physical PARTID space.</li>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-3-Partition-Identifiers--PARTIDs-/-D21-3-2-The-Default-PARTID?lang=en#mpam_default_partid">Default PARTID</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>.</li>
</ul></td>
</tr>
</tbody>
</table>

</div>

</div>
