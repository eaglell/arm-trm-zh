##### ​I5.3.57
PMSSCR_EL1, Performance Monitors Snapshot Status and Capture
Register

##### I5.3.57 PMSSCR_EL1, Performance Monitors Snapshot Status and Capture Register

The PMSSCR_EL1 characteristics are:

Purpose  
Holds status information about the captured counters and provides a mechanism for software to initiate a sample.

<!-- -->

Configuration  
External register PMSSCR_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-22-PMSSCR-EL1--Performance-Monitors-Snapshot-Status-and-Capture-Register?lang=en#reg_aarch64_pmsscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-22-PMSSCR-EL1--Performance-Monitors-Snapshot-Status-and-Capture-Register?lang=en#reg_aarch64_pmsscr_el1">PMSSCR_EL1[63:0]</a>.

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMSSCR_EL1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
PMSSCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="pmu_pmsscr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b038?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b038" />

</div>

<span id="field_pmu_pmsscr_el1_fieldset_0_reserved">Bits \[63:33\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmsscr_el1_fieldset_0_nc">NC, bit \[32\]</span>  
No Capture. Indicates whether the PMU counters have been captured.

| **NC** | **Meaning**                |
|--------|----------------------------|
| `'0'`  | PMU counters captured.     |
| `'1'`  | PMU counters not captured. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

<span id="field_PMU_PMSSCR_EL1_fieldset_0_Reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmsscr_el1_fieldset_0_ss">SS, bit \[0\]</span>  
Snapshot Capture and Status.

<table>
<thead>
<tr class="header">
<th><strong>SS</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>On a read, the Capture event has completed.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>On a read, the Capture event has not completed.</p>
<p>On a write, request a Capture event.</p></td>
</tr>
</tbody>
</table>

A write of 0 to this field is ignored.

It is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether a Capture event has completed if this field is modified when the Capture event is ongoing.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is RO.
- When PMU capture events are disabled, access to this field is RO.
- Otherwise, access to this field is RW.

###### Accessing PMSSCR_EL1

Accesses to this register use the following encodings:

Accessible at offset `0xE30` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
