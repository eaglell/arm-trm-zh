##### ​G8.2.84
ID_DFR0, Debug Feature Register 0

##### G8.2.84 ID_DFR0, Debug Feature Register 0

The ID_DFR0 characteristics are:

Purpose  
Provides top-level information about the debug system in AArch32 state.

Must be interpreted with the Main ID Register, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-113-MIDR--Main-ID-Register?lang=en#reg_aarch32_midr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-113-MIDR--Main-ID-Register?lang=en#reg_aarch32_midr">MIDR</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_DFR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-100-ID-DFR0-EL1--AArch32-Debug-Feature-Register-0?lang=en#reg_aarch64_id_dfr0_el1">ID_DFR0_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_DFR0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_DFR0 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_dfr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7a0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7a0" />

</div>

<span id="field_aarch32_id_dfr0_fieldset_0_tracefilt">TraceFilt, bits \[31:28\]</span>  
Armv8.4 Self-hosted Trace Extension version.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TraceFilt** | **Meaning**                                          |
|---------------|------------------------------------------------------|
| `'0000'`      | Armv8.4 Self-hosted Trace Extension not implemented. |
| `'0001'`      | Armv8.4 Self-hosted Trace Extension implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a> implements the functionality identified by the value `'0001'`.

From Armv8.4, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_etmv4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_etmv4">FEAT_ETMv4</a> is implemented, the value `'0000'` is not permitted.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_perfmon">PerfMon, bits \[27:24\]</span>  
Performance Monitors Extension version.

This field does not follow the standard ID scheme, but uses the alternative ID scheme described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babiajea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babiajea">‘Alternative ID scheme used for the Performance Monitors Extension version’</a>.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>PerfMon</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>Performance Monitors Extension not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Performance Monitors Extension, PMUv1 implemented.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>Performance Monitors Extension, PMUv2 implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>Performance Monitors Extension, PMUv3 implemented.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0100'</code></p></td>
<td><p>PMUv3 for Armv8.1. As <code>'0011'</code>, and adds support for:</p>
<ul>
<li>Extended 16-bit <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-11-PMEVTYPER-n---Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch32_pmevtypern" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-11-PMEVTYPER-n---Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch32_pmevtypern">PMEVTYPER&lt;n&gt;</a>.evtCount field.</li>
<li>If EL2 is implemented, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.HPMD control.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0101'</code></p></td>
<td><p>PMUv3 for Armv8.4. As <code>'0100'</code>, and adds support for the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-34-PMMIR--Performance-Monitors-Machine-Identification-Register?lang=en#reg_aarch32_pmmir" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-34-PMMIR--Performance-Monitors-Machine-Identification-Register?lang=en#reg_aarch32_pmmir">PMMIR</a> register.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0110'</code></p></td>
<td><p>PMUv3 for Armv8.5. As <code>'0101'</code>, and adds support for:</p>
<ul>
<li>64-bit event counters.</li>
<li>If EL2 is implemented, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.HCCD control.</li>
<li>If EL3 is implemented, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-35-SDCR--Secure-Debug-Control-Register?lang=en#reg_aarch32_sdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-35-SDCR--Secure-Debug-Control-Register?lang=en#reg_aarch32_sdcr">SDCR</a>.SCCD control.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0111'</code></p></td>
<td><p>PMUv3 for Armv8.7. As <code>'0110'</code>, and adds support for:</p>
<ul>
<li>The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-9-PMCR--Performance-Monitors-Control-Register?lang=en#reg_aarch32_pmcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-9-PMCR--Performance-Monitors-Control-Register?lang=en#reg_aarch32_pmcr">PMCR</a>.FZO and, if EL2 is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.HPMFZO controls.</li>
<li>If EL3 is implemented and using AArch64, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.{MPMX,MCCD} controls.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'1000'</code></p></td>
<td><p>PMUv3 for Armv8.8. As <code>'0111'</code>, and:</p>
<ul>
<li>Extends the Common event number space to include <code>0x0040</code> to <code>0x00BF</code> and <code>0x4040</code> to <code>0x40BF</code>.</li>
<li>Removes the <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors if a reserved or unimplemented PMU event number is selected.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'1001'</code></p></td>
<td><p>PMUv3 for Armv8.9. As <code>'1000'</code>, and:</p>
<ul>
<li>Updates the definitions of existing PMU events.</li>
<li>Adds support for the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-28-EDECR--External-Debug-Execution-Control-Register?lang=en#reg_ext_edecr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-28-EDECR--External-Debug-Execution-Control-Register?lang=en#reg_ext_edecr">EDECR</a>.PME control.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'1111'</code></p></td>
<td><p><span class="small">IMPLEMENTATION DEFINED</span> form of performance monitors supported, PMUv3 not supported. Arm does not recommend this value for new implementations.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> implements the functionality identified by the value `'0011'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pmuv3p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pmuv3p1">FEAT_PMUv3p1</a> implements the functionality identified by the value `'0100'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_pmuv3p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_pmuv3p4">FEAT_PMUv3p4</a> implements the functionality identified by the value `'0101'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_pmuv3p5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_pmuv3p5">FEAT_PMUv3p5</a> implements the functionality identified by the value `'0110'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_pmuv3p7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_pmuv3p7">FEAT_PMUv3p7</a> implements the functionality identified by the value `'0111'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8">FEAT_PMUv3p8</a> implements the functionality identified by the value `'1000'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3p9">FEAT_PMUv3p9</a> implements the functionality identified by the value `'1001'`.

In any Armv8 implementation, the values `'0001'` and `'0010'` are not permitted.

From Armv8.1, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is implemented, the value `'0011'` is not permitted.

From Armv8.4, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is implemented, the value `'0100'` is not permitted.

From Armv8.5, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is implemented, the value `'0101'` is not permitted.

From Armv8.7, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is implemented, the value `'0110'` is not permitted.

From Armv8.8, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is implemented, the value `'0111'` is not permitted.

From Armv8.9, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a> is implemented, the value `'1000'` is not permitted.

> #### Note
>
> In Armv7, the value `'0000'` can mean that PMUv1 is implemented. PMUv1 and PMUv2 are not permitted in an Armv8 implementation.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_mprofdbg">MProfDbg, bits \[23:20\]</span>  
M-profile Debug. Support for memory-mapped debug model for M-profile processors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MProfDbg** | **Meaning**                                                          |
|--------------|----------------------------------------------------------------------|
| `'0000'`     | Not supported.                                                       |
| `'0001'`     | Support for M-profile Debug architecture, with memory-mapped access. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_mmaptrc">MMapTrc, bits \[19:16\]</span>  
Memory-mapped Trace. Support for memory-mapped trace model.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MMapTrc** | **Meaning**                                                    |
|-------------|----------------------------------------------------------------|
| `'0000'`    | Not supported.                                                 |
| `'0001'`    | Support for Arm trace architecture, with memory-mapped access. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

For more information, see the Arm® Embedded Trace Macrocell Architecture Specification, ETMv4 (ARM IHI 0064).

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_coptrc">CopTrc, bits \[15:12\]</span>  
Support for System registers-based trace model, using registers in the coproc == `'1110'` encoding space.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CopTrc** | **Meaning**                                                       |
|------------|-------------------------------------------------------------------|
| `'0000'`   | Not supported.                                                    |
| `'0001'`   | Support for Arm trace architecture, with System registers access. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

For more information, see the Arm® Embedded Trace Macrocell Architecture Specification, ETMv4 (ARM IHI 0064).

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_mmapdbg">MMapDbg, bits \[11:8\]</span>  
Memory-mapped Debug. Support for Armv7 memory-mapped debug model for A and R-profile processors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MMapDbg** | **Meaning**                                                            |
|-------------|------------------------------------------------------------------------|
| `'0000'`    | Not supported.                                                         |
| `'0100'`    | Support for Armv7, v7 Debug architecture, with memory-mapped access.   |
| `'0101'`    | Support for Armv7, v7.1 Debug architecture, with memory-mapped access. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

The optional memory map defined by Armv8 is not compatible with Armv7.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_copsdbg">CopSDbg, bits \[7:4\]</span>  
Support for a System registers-based Secure debug model, using registers in the coproc = `'1110'` encoding space, for an A-profile processor that includes EL3.

If EL3 is not implemented and the implemented Security state is Non-secure state, this field is <span class="small">RES0</span>. Otherwise, this field reads the same as bits \[3:0\].

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_dfr0_fieldset_0_copdbg">CopDbg, bits \[3:0\]</span>  
Debug architecture version. Indicates presence of Armv8 debug architecture.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CopDbg** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | Not supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'0010'`   | Armv6, v6 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'0011'`   | Armv6, v6.1 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'0100'`   | Armv7, v7 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'0101'`   | Armv7, v7.1 Debug architecture, with System registers access.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'0110'`   | Armv8 debug architecture.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `'0111'`   | Armv8.1 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a>.   |
| `'1000'`   | Armv8.2 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2">FEAT_Debugv8p2</a>.   |
| `'1001'`   | Armv8.4 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4">FEAT_Debugv8p4</a>.   |
| `'1010'`   | Armv8.8 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8">FEAT_Debugv8p8</a>.   |
| `'1011'`   | Armv8.9 debug architecture, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a>. |

All other values are reserved.

The values `'0000'`, `'0010'`, `'0011'`, `'0100'`, and `'0101'` are not permitted in Armv8.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a> implements the functionality identified by the value `'0111'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2">FEAT_Debugv8p2</a> implements the functionality identified by the value `'1000'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_debugv8p4">FEAT_Debugv8p4</a> implements the functionality identified by the value `'1001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8">FEAT_Debugv8p8</a> implements the functionality identified by the value `'1010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> implements the functionality identified by the value `'1011'`.

From Armv8.1, when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a> is implemented the value `'0110'` is not permitted.

From Armv8.2, the values `'0110'` and `'0111'` are not permitted.

From Armv8.4, the value `'1000'` is not permitted.

From Armv8.8, the value `'1001'` is not permitted.

From Armv8.9, the value `'1010'` is not permitted.

Access to this field is RO.

###### Accessing ID_DFR0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0001'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_DFR0();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_DFR0();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_DFR0();
    end;
