##### ​D24.7.7
PMBSR_EL3, Profiling Buffer Syndrome Register (EL3)

##### D24.7.7 PMBSR_EL3, Profiling Buffer Syndrome Register (EL3)

The PMBSR_EL3 characteristics are:

Purpose  
Provides syndrome information to software for a Profiling Buffer management event.

<!-- -->

Configuration  
This register is present only when FEAT_SPE_EXC is implemented and EL3 is implemented. Otherwise, direct accesses to PMBSR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMBSR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmbsr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a990?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a990" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2">MSS2, bits \[55:32\]</span>  
Management event Specific Syndrome 2. Contains syndrome specific to the management event.

The syndrome contents for each management event are described in the following sections.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_0">MSS2 encoding for other Profiling Buffer management events</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad42?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad42" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_0_reserved">Bits \[23:0\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1">MSS2 encoding for stage 1 or stage 2 Data Aborts on write to Profiling Buffer</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae21?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae21" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_reserved">Bits \[23:12\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_hdbssf">HDBSSF, bit \[11\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_hdbssf_hdbssf">When FEAT_HDBSS is implemented:</span>  
Host Dirty state Status Structure fault.

Indicates whether the fault was caused by HDBSS.

| **HDBSSF** | **Meaning**                    |
|------------|--------------------------------|
| `'0'`      | Fault was not caused by HDBSS. |
| `'1'`      | Fault was caused by HDBSS.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_hdbssf_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_PMBSR_EL3_fieldset_0_MSS2_fieldset_1_Reserved">Bits \[10:9\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_toplevel">TopLevel, bit \[8\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_toplevel_toplevel">When FEAT_THE is implemented:</span>  
TopLevel. Indicates if the fault was due to TopLevel.

| **TopLevel** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Fault is not due to TopLevel. |
| `'1'`        | Fault is due to TopLevel.     |

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_toplevel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_assuredonly">AssuredOnly, bit \[7\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_assuredonly_assuredonly">When FEAT_THE is implemented, PMBSR_EL3.EC == `'100101'`, and GetPMBSR_EL3_FSC() IN {`'0011xx'`}:</span>  
AssuredOnly flag. If a memory access generates a stage 2 Data Abort, then this field holds information about the fault.

| **AssuredOnly** | **Meaning**                           |
|-----------------|---------------------------------------|
| `'0'`           | Data Abort is not due to AssuredOnly. |
| `'1'`           | Data Abort is due to AssuredOnly.     |

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_assuredonly_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_overlay">Overlay, bit \[6\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_overlay_overlay">When FEAT_S1POE is implemented or FEAT_S2POE is implemented:</span>  
Overlay flag. If a memory access generates a Data Abort for a Permission fault, then this field holds information about the fault.

| **Overlay** | **Meaning**                                   |
|-------------|-----------------------------------------------|
| `'0'`       | Data Abort is not due to Overlay Permissions. |
| `'1'`       | Data Abort is due to Overlay Permissions.     |

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_overlay_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_dirtybit">DirtyBit, bit \[5\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_dirtybit_dirtybit">When (FEAT_S1PIE is implemented or FEAT_S2PIE is implemented) and GetPMBSR_EL3_FSC() IN {`'0011xx'`}:</span>  
DirtyBit flag. If a write access to memory generates a Data Abort for a Permission fault using Indirect Permission, then this field holds information about the fault.

| **DirtyBit** | **Meaning**                                 |
|--------------|---------------------------------------------|
| `'0'`        | Permission Fault is not due to dirty state. |
| `'1'`        | Permission Fault is due to dirty state.     |

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1_dirtybit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bits \[4:0\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_2">MSS2 encoding for Granule Protection Check faults on write to Profiling Buffer</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a86c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a86c" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_2_reserved">Bits \[23:0\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_3">MSS2 encoding for Profiling Buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ade6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ade6" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_3_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[23:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="field_aarch64_pmbsr_el3_fieldset_0_ec">EC, bits \[31:26\]</span>  
Event class. Top-level description of the cause of the Profiling Buffer management event.

<table>
<thead>
<tr class="header">
<th><strong>EC</strong></th>
<th><strong>Meaning</strong></th>
<th><strong>MSS</strong></th>
<th><strong>MSS2</strong></th>
<th><strong>Applies when</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'000000'</code></p></td>
<td><p>Other Profiling Buffer management event. All Profiling Buffer management events other than those described by the other defined Event class codes.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_0">MSS encoding for other Profiling Buffer management events</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_0">MSS2 encoding for other Profiling Buffer management events</a></p></td>
<td></td>
</tr>
<tr class="even">
<td><p><code>'011110'</code></p></td>
<td><p>Granule Protection Check fault on write to Profiling Buffer, other than Granule Protection Fault (GPF). That is, any of the following:</p>
<ul>
<li>Granule Protection Table (GPT) address size fault.</li>
<li>GPT walk fault.</li>
<li>External abort on GPT fetch.</li>
</ul>
<p>A GPF on translation table walk or update is reported as either a Stage 1 or Stage 2 Data Abort, as appropriate. Other GPFs are reported as a Stage 1 Data Abort.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_2">MSS encoding for Granule Protection Check faults on write to Profiling Buffer</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_2">MSS2 encoding for Granule Protection Check faults on write to Profiling Buffer</a></p></td>
<td><p>When FEAT_RME is implemented</p></td>
</tr>
<tr class="odd">
<td><p><code>'011111'</code></p></td>
<td><p>Profiling Buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_3">MSS encoding for Profiling Buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_3">MSS2 encoding for Profiling Buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</a></p></td>
<td></td>
</tr>
<tr class="even">
<td><p><code>'100100'</code></p></td>
<td><p>Stage 1 Data Abort on write to Profiling Buffer.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1">MSS encoding for stage 1 or stage 2 Data Aborts on write to Profiling Buffer</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1">MSS2 encoding for stage 1 or stage 2 Data Aborts on write to Profiling Buffer</a></p></td>
<td></td>
</tr>
<tr class="odd">
<td><p><code>'100101'</code></p></td>
<td><p>Stage 2 Data Abort on write to Profiling Buffer.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1">MSS encoding for stage 1 or stage 2 Data Aborts on write to Profiling Buffer</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-7-PMBSR-EL3--Profiling-Buffer-Syndrome-Register--EL3-?lang=en#fieldset_aarch64_pmbsr_el3_fieldset_0_mss2_fieldset_1">MSS2 encoding for stage 1 or stage 2 Data Aborts on write to Profiling Buffer</a></p></td>
<td></td>
</tr>
</tbody>
</table>

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_PMBSR_EL3_fieldset_0_Reserved">Bits \[25:20\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmbsr_el3_fieldset_0_dl">DL, bit \[19\]</span>  
Partial record lost. Following a buffer management event, indicates whether the last record written to the Profiling Buffer is complete. PMBSR_EL3.DL is also set to 1 when an asynchronous External abort is reported to the SPU.

| **DL** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-4-PMBPTR-EL1--Profiling-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_pmbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-4-PMBPTR-EL1--Profiling-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_pmbptr_el1">PMBPTR_EL1</a> points to the first byte after the last complete record written to the Profiling Buffer by the SPU, and no asynchronous External abort has been reported to the SPU.                                                                                                   |
| `'1'`  | Part of a record was lost because of a Profiling Buffer management event, or an asynchronous External abort has been reported to the SPU. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-4-PMBPTR-EL1--Profiling-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_pmbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-4-PMBPTR-EL1--Profiling-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_pmbptr_el1">PMBPTR_EL1</a> might not be the address of the first byte after the last complete sample record written to the Profiling Buffer by the SPU. |

When the SPU sets this bit to 1, software must not assume that there is any valid data between the end of the last complete record and PMBPTR_EL1. If software restarts profiling from the saved PMBPTR_EL1 value, then this might result in buffer contents that software cannot parse. If PMBSR_EL3.EA is also set to 1 by the SPU, then software must not assume that any valid data has been written to the Profiling Buffer.

This bit is <span class="small">RES0</span> if there are no circumstances when the PE would ever set this bit to 1 as a result of a Profiling Buffer management event.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_ea">EA, bit \[18\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_ea_ea">When the PE sets this bit as the result of an External abort:</span>  
External abort.

| **EA** | **Meaning**                                                                         |
|--------|-------------------------------------------------------------------------------------|
| `'0'`  | An External abort has not been asserted.                                            |
| `'1'`  | An External abort has been asserted and detected by the Statistical Profiling Unit. |

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this field is set to 1 or is unchanged by the PE when a write by the Statistical Profiling Unit generates an External abort on a translation table walk, translation table update, or GPT walk that is reported as an MMU fault. When FEAT_SPEv1p3 is implemented, this field is not set to 1 by the PE for any other Profiling Buffer management event.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmbsr_el3_fieldset_0_ea_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmbsr_el3_fieldset_0_s">S, bit \[17\]</span>  
Service. Indicates that a Profiling Buffer management event has been recorded.

| **S** | **Meaning**                                                     |
|-------|-----------------------------------------------------------------|
| `'0'` | No Profiling Buffer management event for EL3 has been recorded. |
| `'1'` | A Profiling Buffer management event for EL3 has been recorded.  |

When FEAT_SPE_EXC is implemented, this field indicates a management event for EL3.

If the SPE Profiling exception for EL3 is enabled, then when this field is 1, an SPE Profiling exception for EL3 is pending

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_pmbsr_el3_fieldset_0_coll">COLL, bit \[16\]</span>  
Collision detected.

| **COLL** | **Meaning**                                |
|----------|--------------------------------------------|
| `'0'`    | No collision events detected.              |
| `'1'`    | At least one collision event was recorded. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss">MSS, bits \[15:0\]</span>  
Management Event Specific Syndrome. Contains syndrome specific to the Profiling Buffer management event.

The syndrome contents for each Profiling Buffer management event are described in the following sections.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_0">MSS encoding for other Profiling Buffer management events</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89edc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89edc" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_0_reserved">Bits \[15:6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_0_bsc">BSC, bits \[5:0\]</span>  
Profiling Buffer status code

| **BSC**    | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'000000'` | Collection not stopped, or access not allowed.                  |
| `'000001'` | Profiling Buffer filled.                                        |
| `'000100'` | Buffer size. The requested Profiling Buffer size was too large. |

All other values are reserved.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1">MSS encoding for stage 1 or stage 2 Data Aborts on write to Profiling Buffer</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a40c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a40c" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1_s1ptw">S1PTW, bit \[7\]</span>  
<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1_s1ptw_s1ptw">When FEAT_SPE_EXC is implemented:</span>  
For a stage 2 fault, indicates whether the fault was a stage 2 fault on an access made for a stage 1 translation table walk.

| **S1PTW** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'0'`     | Fault not on a stage 2 translation for a stage 1 translation walk.            |
| `'1'`     | Fault on the stage 2 translation of an access for a stage 1 translation walk. |

For any abort other than a stage 2 fault this bit is <span class="small">RES0</span>.

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1_s1ptw_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_PMBSR_EL3_fieldset_0_MSS_fieldset_1_Reserved">Bit \[6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_1_fsc">FSC, bits \[5:0\]</span>  
Fault status code

| **FSC**    | **Meaning**                                                                                                                   | **Applies when**                                              |
|------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| `'000000'` | Address size fault, level 0 of translation or translation table base register.                                                |                                                               |
| `'000001'` | Address size fault, level 1.                                                                                                  |                                                               |
| `'000010'` | Address size fault, level 2.                                                                                                  |                                                               |
| `'000011'` | Address size fault, level 3.                                                                                                  |                                                               |
| `'000100'` | Translation fault, level 0.                                                                                                   |                                                               |
| `'000101'` | Translation fault, level 1.                                                                                                   |                                                               |
| `'000110'` | Translation fault, level 2.                                                                                                   |                                                               |
| `'000111'` | Translation fault, level 3.                                                                                                   |                                                               |
| `'001001'` | Access flag fault, level 1.                                                                                                   |                                                               |
| `'001010'` | Access flag fault, level 2.                                                                                                   |                                                               |
| `'001011'` | Access flag fault, level 3.                                                                                                   |                                                               |
| `'001000'` | Access flag fault, level 0.                                                                                                   | When FEAT_LPA2 is implemented                                 |
| `'001100'` | Permission fault, level 0.                                                                                                    | When FEAT_LPA2 is implemented                                 |
| `'001101'` | Permission fault, level 1.                                                                                                    |                                                               |
| `'001110'` | Permission fault, level 2.                                                                                                    |                                                               |
| `'001111'` | Permission fault, level 3.                                                                                                    |                                                               |
| `'010000'` | Synchronous External abort, not on translation table walk or hardware update of translation table.                            |                                                               |
| `'010001'` | Asynchronous External abort.                                                                                                  |                                                               |
| `'010010'` | Synchronous External abort on translation table walk or hardware update of translation table, level -2.                       | When FEAT_D128 is implemented                                 |
| `'010011'` | Synchronous External abort on translation table walk or hardware update of translation table, level -1.                       | When FEAT_LPA2 is implemented                                 |
| `'010100'` | Synchronous External abort on translation table walk or hardware update of translation table, level 0.                        |                                                               |
| `'010101'` | Synchronous External abort on translation table walk or hardware update of translation table, level 1.                        |                                                               |
| `'010110'` | Synchronous External abort on translation table walk or hardware update of translation table, level 2.                        |                                                               |
| `'010111'` | Synchronous External abort on translation table walk or hardware update of translation table, level 3.                        |                                                               |
| `'011011'` | Synchronous parity or ECC error on memory access on translation table walk or hardware update of translation table, level -1. | When FEAT_LPA2 is implemented and FEAT_RAS is not implemented |
| `'100001'` | Alignment fault.                                                                                                              |                                                               |
| `'100010'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -2.                         | When FEAT_D128 is implemented and FEAT_RME is implemented     |
| `'100011'` | Granule Protection Fault on translation table walk or hardware update of translation table, level -1.                         | When FEAT_RME is implemented and FEAT_LPA2 is implemented     |
| `'100100'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 0.                          | When FEAT_RME is implemented                                  |
| `'100101'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 1.                          | When FEAT_RME is implemented                                  |
| `'100110'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 2.                          | When FEAT_RME is implemented                                  |
| `'100111'` | Granule Protection Fault on translation table walk or hardware update of translation table, level 3.                          | When FEAT_RME is implemented                                  |
| `'101000'` | Granule Protection Fault, not on translation table walk or hardware update of translation table.                              | When FEAT_RME is implemented                                  |
| `'101001'` | Address size fault, level -1.                                                                                                 | When FEAT_LPA2 is implemented                                 |
| `'101010'` | Translation fault, level -2.                                                                                                  | When FEAT_D128 is implemented                                 |
| `'101011'` | Translation fault, level -1.                                                                                                  | When FEAT_LPA2 is implemented                                 |
| `'101100'` | Address Size fault, level -2.                                                                                                 | When FEAT_D128 is implemented                                 |
| `'110000'` | TLB conflict abort.                                                                                                           |                                                               |
| `'110001'` | Unsupported atomic hardware update fault.                                                                                     | When FEAT_HAF is implemented                                  |

All other values are reserved.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether each of the Access Flag fault, asynchronous External abort and synchronous External abort, Alignment fault, and TLB Conflict abort values can be generated by the PE. For more information see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-3-Faults-and-watchpoints?lang=en#chdghbbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-3-Faults-and-watchpoints?lang=en#chdghbbg">‘Faults and Watchpoints’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_2">MSS encoding for Granule Protection Check faults on write to Profiling Buffer</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b097?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b097" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_2_reserved">Bits \[15:0\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_3">MSS encoding for Profiling Buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</span>  
<div id="aarch64_pmbsr_el3_fieldset_0_mss_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a79e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a79e" />

</div>

<span id="field_aarch64_pmbsr_el3_fieldset_0_mss_fieldset_3_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[15:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing PMBSR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMBSR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1001'` | `'1010'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SPE_EXC) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMBSR_EL3();
    end;

###### `MSR PMBSR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1001'` | `'1010'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_SPE_EXC) && HaveEL(EL3)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWritePMBSR_EL3(X{64}(t));
    end;
