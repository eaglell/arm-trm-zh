##### ​H9.3.19
TRCCONFIGR, Trace Configuration Register

##### H9.3.19 TRCCONFIGR, Trace Configuration Register

The TRCCONFIGR characteristics are:

Purpose  
Controls the tracing options.

<!-- -->

Configuration  
External register TRCCONFIGR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCONFIGR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCONFIGR is a 32-bit register.

###### Field descriptions

<div id="ext_trcconfigr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a966?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a966" />

</div>

<span id="field_ext_trcconfigr_fieldset_0_reserved">Bits \[31:19\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_ito">ITO, bit \[18\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_ito_ito">When TRCIDR0.ITE == `'1'`:</span>  
Instrumentation Trace Override.

| **ITO** | **Meaning**                              |
|---------|------------------------------------------|
| `'0'`   | Instrumentation Trace Override disabled. |
| `'1'`   | Instrumentation Trace Override enabled.  |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_ito_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_TRCCONFIGR_fieldset_0_Reserved">Bits \[17:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_vmidopt">VMIDOPT, bit \[15\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_vmidopt_vmidopt">When TRCIDR2.VMIDOPT == `'01'`:</span>  
Virtual context identifier selection control.

| **VMIDOPT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID is used as the Virtual context identifier. |
| `'1'`       | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.PROCID is used as the Virtual context identifier.                  |

<span id="field_ext_trcconfigr_fieldset_0_vmidopt_reserved">When TRCIDR2.VMIDOPT == `'00'`:</span>  
Reserved, <span class="small">RES0</span>.

Virtual context identifier selection control.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a>.VMID is used as the Virtual context identifier.

<span id="field_ext_TRCCONFIGR_fieldset_0_VMIDOPT_Reserved">When TRCIDR2.VMIDOPT == `'10'`:</span>  
Reserved, <span class="small">RES1</span>.

Virtual context identifier selection control.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.PROCID is used as the Virtual context identifier.

Otherwise:  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_qe">QE, bits \[14:13\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_qe_qe">When TRCIDR0.QSUPP == `'01'`:</span>  
Q element generation control.

<table>
<thead>
<tr class="header">
<th><strong>QE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Q elements are disabled.</p></td>
</tr>
<tr class="even">
<td><p><code>'01'</code></p></td>
<td><p>Q elements with instruction counts are enabled.</p>
<p>Q elements without instruction counts are disabled.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

<span id="field_ext_TRCCONFIGR_fieldset_0_QE_QE">When TRCIDR0.QSUPP == `'10'`:</span>  
Q element generation control.

<table>
<thead>
<tr class="header">
<th><strong>QE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Q elements are disabled.</p></td>
</tr>
<tr class="even">
<td><p><code>'11'</code></p></td>
<td><p>Q elements with instruction counts are enabled.</p>
<p>Q elements without instruction counts are enabled.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

When TRCIDR0.QSUPP == `'11'`:  
Q element generation control.

<table>
<thead>
<tr class="header">
<th><strong>QE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Q elements are disabled.</p></td>
</tr>
<tr class="even">
<td><p><code>'01'</code></p></td>
<td><p>Q elements with instruction counts are enabled.</p>
<p>Q elements without instruction counts are disabled.</p></td>
</tr>
<tr class="odd">
<td><p><code>'11'</code></p></td>
<td><p>Q elements with instruction counts are enabled.</p>
<p>Q elements without instruction counts are enabled.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

<span id="field_ext_trcconfigr_fieldset_0_qe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_rs">RS, bit \[12\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_rs_rs">When TRCIDR0.RETSTACK == `'1'`:</span>  
Return stack control.

| **RS** | **Meaning**               |
|--------|---------------------------|
| `'0'`  | Return stack is disabled. |
| `'1'`  | Return stack is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_rs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_ts">TS, bit \[11\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_ts_ts">When TRCIDR0.TSSIZE != `'00000'`:</span>  
Global timestamp tracing control.

| **TS** | **Meaning**                           |
|--------|---------------------------------------|
| `'0'`  | Global timestamp tracing is disabled. |
| `'1'`  | Global timestamp tracing is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_ts_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[10:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_vmid">VMID, bit \[7\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_vmid_vmid">When TRCIDR2.VMIDSIZE != `'00000'`:</span>  
Virtual context identifier tracing control.

| **VMID** | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0'`    | Virtual context identifier tracing is disabled. |
| `'1'`    | Virtual context identifier tracing is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_vmid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_cid">CID, bit \[6\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_cid_cid">When TRCIDR2.CIDSIZE != `'00000'`:</span>  
Context identifier tracing control.

| **CID** | **Meaning**                             |
|---------|-----------------------------------------|
| `'0'`   | Context identifier tracing is disabled. |
| `'1'`   | Context identifier tracing is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_cid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_cci">CCI, bit \[4\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_cci_cci">When TRCIDR0.TRCCCI == `'1'`:</span>  
Cycle counting instruction tracing control.

| **CCI** | **Meaning**                                     |
|---------|-------------------------------------------------|
| `'0'`   | Cycle counting instruction tracing is disabled. |
| `'1'`   | Cycle counting instruction tracing is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_cci_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcconfigr_fieldset_0_bb">BB, bit \[3\]</span>  
<span id="field_ext_trcconfigr_fieldset_0_bb_bb">When TRCIDR0.TRCBB == `'1'`:</span>  
Branch broadcasting control.

| **BB** | **Meaning**                      |
|--------|----------------------------------|
| `'0'`  | Branch broadcasting is disabled. |
| `'1'`  | Branch broadcasting is enabled.  |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trcconfigr_fieldset_0_bb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[2:1\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[0\]  
Reserved, <span class="small">RES1</span>.

###### Accessing TRCCONFIGR

Must always be programmed.

TRCCONFIGR.QE must be set to `'00'` if TRCCONFIGR.BB is not 0.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCCONFIGR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x010`    | TRCCONFIGR   |

Accessible as follows:

- When OSLockStatus(), or !IsTraceCorePowered(), or !AllowExternalTraceAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
