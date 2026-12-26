##### ​D24.4.8
TRBSR_EL2, Trace Buffer Syndrome Register (EL2)

##### D24.4.8 TRBSR_EL2, Trace Buffer Syndrome Register (EL2)

The TRBSR_EL2 characteristics are:

Purpose  
Provides syndrome information to software for a trace buffer management event.

<!-- -->

Configuration  
This register is present only when FEAT_TRBE_EXC is implemented. Otherwise, direct accesses to TRBSR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
TRBSR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trbsr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b302?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b302" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2">MSS2, bits \[55:32\]</span>  
Management event Specific Syndrome 2. Contains syndrome specific to the management event.

The syndrome contents for each management event are described in the following sections.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_0">MSS2 encoding for other trace buffer management events</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9e6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9e6" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_0_reserved">Bits \[23:0\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1">MSS2 encoding for stage 1 or stage 2 Data Aborts on write to trace buffer</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9ce?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9ce" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_reserved">Bits \[23:12\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_hdbssf">HDBSSF, bit \[11\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_hdbssf_hdbssf">When FEAT_HDBSS is implemented:</span>  
Host Dirty state Status Structure fault.

Indicates whether the fault was caused by HDBSS.

| **HDBSSF** | **Meaning**                    |
|------------|--------------------------------|
| `'0'`      | Fault was not caused by HDBSS. |
| `'1'`      | Fault was caused by HDBSS.     |

For any other fault, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_hdbssf_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_TRBSR_EL2_fieldset_0_MSS2_fieldset_1_Reserved">Bits \[10:9\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_toplevel">TopLevel, bit \[8\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_toplevel_toplevel">When FEAT_THE is implemented:</span>  
TopLevel. Indicates if the fault was due to TopLevel.

| **TopLevel** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Fault is not due to TopLevel. |
| `'1'`        | Fault is due to TopLevel.     |

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_toplevel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_assuredonly">AssuredOnly, bit \[7\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_assuredonly_assuredonly">When FEAT_THE is implemented, TRBSR_EL2.EC == `'100101'`, and GetTRBSR_EL2_FSC() IN {`'0011xx'`}:</span>  
AssuredOnly flag. If a memory access generates a stage 2 Data Abort, then this field holds information about the fault.

| **AssuredOnly** | **Meaning**                           |
|-----------------|---------------------------------------|
| `'0'`           | Data Abort is not due to AssuredOnly. |
| `'1'`           | Data Abort is due to AssuredOnly.     |

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_assuredonly_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_overlay">Overlay, bit \[6\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_overlay_overlay">When FEAT_S1POE is implemented or FEAT_S2POE is implemented:</span>  
Overlay flag. If a memory access generates a Data Abort for a Permission fault, then this field holds information about the fault.

| **Overlay** | **Meaning**                                   |
|-------------|-----------------------------------------------|
| `'0'`       | Data Abort is not due to Overlay Permissions. |
| `'1'`       | Data Abort is due to Overlay Permissions.     |

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_overlay_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_dirtybit">DirtyBit, bit \[5\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_dirtybit_dirtybit">When (FEAT_S1PIE is implemented or FEAT_S2PIE is implemented) and GetTRBSR_EL2_FSC() IN {`'0011xx'`}:</span>  
DirtyBit flag. If a write access to memory generates a Data Abort for a Permission fault using Indirect Permission, then this field holds information about the fault.

| **DirtyBit** | **Meaning**                                 |
|--------------|---------------------------------------------|
| `'0'`        | Permission Fault is not due to dirty state. |
| `'1'`        | Permission Fault is due to dirty state.     |

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1_dirtybit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bits \[4:0\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_2">MSS2 encoding for Granule Protection Check faults on write to trace buffer</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss2_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a104?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a104" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_2_reserved">Bits \[23:0\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_3">MSS2 encoding for trace buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss2_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b274?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b274" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_3_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[23:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="field_aarch64_trbsr_el2_fieldset_0_ec">EC, bits \[31:26\]</span>  
Event class. Top-level description of the cause of the trace buffer management event.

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
<td><p>Other trace buffer management event. All trace buffer management events other than those described by the other defined Event class codes.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_0">MSS encoding for other trace buffer management events</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_0">MSS2 encoding for other trace buffer management events</a></p></td>
<td></td>
</tr>
<tr class="even">
<td><p><code>'011110'</code></p></td>
<td><p>Granule Protection Check fault on write to trace buffer, other than Granule Protection Fault (GPF). That is, any of the following:</p>
<ul>
<li>Granule Protection Table (GPT) address size fault.</li>
<li>GPT walk fault.</li>
<li>External abort on GPT fetch.</li>
</ul>
<p>A GPF on translation table walk or update is reported as either a Stage 1 or Stage 2 Data Abort, as appropriate. Other GPFs are reported as a Stage 1 Data Abort.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_2">MSS encoding for Granule Protection Check faults on write to trace buffer</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_2">MSS2 encoding for Granule Protection Check faults on write to trace buffer</a></p></td>
<td><p>When FEAT_RME is implemented</p></td>
</tr>
<tr class="odd">
<td><p><code>'011111'</code></p></td>
<td><p>Trace buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_3">MSS encoding for trace buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_3">MSS2 encoding for trace buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</a></p></td>
<td></td>
</tr>
<tr class="even">
<td><p><code>'100100'</code></p></td>
<td><p>Stage 1 Data Abort on write to trace buffer.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1">MSS encoding for stage 1 or stage 2 Data Aborts on write to trace buffer</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1">MSS2 encoding for stage 1 or stage 2 Data Aborts on write to trace buffer</a></p></td>
<td></td>
</tr>
<tr class="odd">
<td><p><code>'100101'</code></p></td>
<td><p>Stage 2 Data Abort on write to trace buffer.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1">MSS encoding for stage 1 or stage 2 Data Aborts on write to trace buffer</a></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-8-TRBSR-EL2--Trace-Buffer-Syndrome-Register--EL2-?lang=en#fieldset_aarch64_trbsr_el2_fieldset_0_mss2_fieldset_1">MSS2 encoding for stage 1 or stage 2 Data Aborts on write to trace buffer</a></p></td>
<td></td>
</tr>
</tbody>
</table>

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_TRBSR_EL2_fieldset_0_Reserved">Bits \[25:23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trbsr_el2_fieldset_0_irq">IRQ, bit \[22\]</span>  
Maintenance status. Indicates that a trace buffer management event has been recorded.

| **IRQ** | **Meaning**                                                 |
|---------|-------------------------------------------------------------|
| `'0'`   | No trace buffer management event for EL2 has been recorded. |
| `'1'`   | A trace buffer management event for EL2 has been recorded.  |

When FEAT_TRBE_EXC is implemented, this field indicates a management event for EL2.

If the TRBE Profiling exception for EL2 is enabled, then when this field is 1, a TRBE Profiling exception for EL2 is pending

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trbsr_el2_fieldset_0_trg">TRG, bit \[21\]</span>  
Triggered.

| **TRG** | **Meaning**                                                                      |
|---------|----------------------------------------------------------------------------------|
| `'0'`   | No Detected Trigger has been observed since this field was last cleared to zero. |
| `'1'`   | A Detected Trigger has been observed since this field was last cleared to zero.  |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_trbsr_el2_fieldset_0_wrap">WRAP, bit \[20\]</span>  
Wrapped.

| **WRAP** | **Meaning**                                                                          |
|----------|--------------------------------------------------------------------------------------|
| `'0'`    | The current write pointer has not wrapped since this field was last cleared to zero. |
| `'1'`    | The current write pointer has wrapped since this field was last cleared to zero.     |

For each byte of trace the Trace Buffer Unit Accepts and writes to the trace buffer at the address in the current write pointer, if the current write pointer is equal to the Limit pointer minus one, the current write pointer is wrapped by setting it to the Base pointer, and this field is set to 1.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[19\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_ea">EA, bit \[18\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_ea_ea">When the PE sets this bit as the result of an External abort:</span>  
External Abort.

| **EA** | **Meaning**                                                                |
|--------|----------------------------------------------------------------------------|
| `'0'`  | An External abort has not been asserted.                                   |
| `'1'`  | An External abort has been asserted and detected by the Trace Buffer Unit. |

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this field is set to 1 or is unchanged by the PE when a write by the Trace Buffer Unit generates an External abort on a translation table walk, translation table update, or GPT walk that is reported as an MMU fault. From Armv9.3, this field is not set to 1 by the PE for any other trace buffer management event.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trbsr_el2_fieldset_0_ea_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trbsr_el2_fieldset_0_s">S, bit \[17\]</span>  
Stopped.

| **S** | **Meaning**                      |
|-------|----------------------------------|
| `'0'` | Collection has not been stopped. |
| `'1'` | Collection is stopped.           |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[16\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss">MSS, bits \[15:0\]</span>  
Management Event Specific Syndrome. Contains syndrome specific to the trace buffer management event.

The syndrome contents for each trace buffer management event are described in the following sections.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_0">MSS encoding for other trace buffer management events</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89feb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89feb" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_0_reserved">Bits \[15:6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_0_bsc">BSC, bits \[5:0\]</span>  
Trace buffer status code

| **BSC**    | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | **Applies when**                  |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| `'000000'` | Collection not stopped, or access not allowed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |                                   |
| `'000001'` | Trace buffer filled. Collection stopped because the current write pointer wrapped to the base pointer and the trace buffer mode is Fill mode.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                   |
| `'000010'` | Trigger Event. Collection stopped because of a Trigger Event. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-10-TRBTRG-EL1--Trace-Buffer-Trigger-Counter-Register?lang=en#reg_aarch64_trbtrg_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-10-TRBTRG-EL1--Trace-Buffer-Trigger-Counter-Register?lang=en#reg_aarch64_trbtrg_el1">TRBTRG_EL1</a> for more information. |                                   |
| `'000011'` | Manual Stop. Collection stopped because of a Manual Stop event. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-7-TRBCR--Trace-Buffer-Control-Register?lang=en#reg_ext_trbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-7-TRBCR--Trace-Buffer-Control-Register?lang=en#reg_ext_trbcr">TRBCR</a>.ManStop for more information.                                                              | When FEAT_TRBE_EXT is implemented |
| `'000100'` | Buffer size. The requested trace buffer size was too large.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                   |

All other values are reserved.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1">MSS encoding for stage 1 or stage 2 Data Aborts on write to trace buffer</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b001?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b001" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1_reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1_s1ptw">S1PTW, bit \[7\]</span>  
<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1_s1ptw_s1ptw">When FEAT_TRBE_EXC is implemented:</span>  
For a stage 2 fault, indicates whether the fault was a stage 2 fault on an access made for a stage 1 translation table walk.

| **S1PTW** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'0'`     | Fault not on a stage 2 translation for a stage 1 translation walk.            |
| `'1'`     | Fault on the stage 2 translation of an access for a stage 1 translation walk. |

For any abort other than a stage 2 fault this bit is <span class="small">RES0</span>.

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1_s1ptw_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_TRBSR_EL2_fieldset_0_MSS_fieldset_1_Reserved">Bit \[6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_1_fsc">FSC, bits \[5:0\]</span>  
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

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_2">MSS encoding for Granule Protection Check faults on write to trace buffer</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0d0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0d0" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_2_reserved">Bits \[15:0\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_trbsr_el2_fieldset_0_mss_fieldset_3">MSS encoding for trace buffer management event for an <span class="small">IMPLEMENTATION DEFINED</span> reason</span>  
<div id="aarch64_trbsr_el2_fieldset_0_mss_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a105?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a105" />

</div>

<span id="field_aarch64_trbsr_el2_fieldset_0_mss_fieldset_3_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[15:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing TRBSR_EL2

The PE might ignore a write to TRBSR_EL2 if any of the following apply:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.E is 1, and either FEAT_TRBE_EXT is not implemented or the Trace Buffer Unit is using Self-hosted mode.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.XE is 1, FEAT_TRBE_EXT is implemented, and the Trace Buffer Unit is using External mode.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `TRBSR_EL2` or `TRBSR_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRBSR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1001'` | `'1011'` | `'011'` |

    if !IsFeatureImplemented(FEAT_TRBE_EXC) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().TRBEE == '00' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TRBEE == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTRBSR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTRBSR_EL2();
    end;

###### `MSR TRBSR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1001'` | `'1011'` | `'011'` |

    if !IsFeatureImplemented(FEAT_TRBE_EXC) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().TRBEE == '00' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TRBEE == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTRBSR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTRBSR_EL2(X{64}(t));
    end;

###### `MRS <Xt>, TRBSR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1011'` | `'011'` |

    if !IsFeatureImplemented(FEAT_TRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRBSR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2TB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} && EffectiveTRFCR_EL2_EE() != '00' && EffectiveTRFCR_EL1_EE() != '00' then
            X{64}(t) = NVMem(0x860);
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBSR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        elsif EffectiveTRFCR_EL2_EE() != '00' && ELIsInHost(EL2) then
            X{64}(t) = DirectReadTRBSR_EL2();
        else
            X{64}(t) = DirectReadTRBSR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRBSR_EL1();
        end;
    end;

###### `MSR TRBSR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1011'` | `'011'` |

    if !IsFeatureImplemented(FEAT_TRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSTBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRBSR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2TB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} && EffectiveTRFCR_EL2_EE() != '00' && EffectiveTRFCR_EL1_EE() != '00' then
            NVMem(0x860) = X{64}(t);
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBSR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSTBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        elsif EffectiveTRFCR_EL2_EE() != '00' && ELIsInHost(EL2) then
            DirectWriteTRBSR_EL2(X{64}(t));
        else
            DirectWriteTRBSR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRBSR_EL1(X{64}(t));
        end;
    end;
