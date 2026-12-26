##### ​H9.2.30 EDHSR,
External Debug Halting Syndrome Register

##### H9.2.30 EDHSR, External Debug Halting Syndrome Register

The EDHSR characteristics are:

Purpose  
Holds syndrome information for a debug event.

<!-- -->

Configuration  
EDHSR is in the Core power domain.

This register is present only when FEAT_EDHSR is implemented. Otherwise, direct accesses to EDHSR are <span class="small">RES0</span>.

The value of this register is <span class="small">UNKNOWN</span> if the PE is in Non-debug state, or if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.STATUS is not `'101011'`.

<!-- -->

Attributes  
EDHSR is a 64-bit register.

###### Field descriptions

<div id="ext_edhsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e3f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e3f" />

</div>

<span id="field_ext_edhsr_fieldset_0_reserved">Bits \[63:41\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edhsr_fieldset_0_gcs">GCS, bit \[40\]</span>  
<span id="field_ext_edhsr_fieldset_0_gcs_gcs">When FEAT_GCS is implemented and FEAT_Debugv8p9 is implemented:</span>  
Guarded control stack data access.

Indicates that the Watchpoint debug event is due to a Guarded control stack data access.

| **GCS** | **Meaning**                                                                   |
|---------|-------------------------------------------------------------------------------|
| `'0'`   | The Watchpoint debug event is not due to a Guarded control stack data access. |
| `'1'`   | The Watchpoint debug event is due to a Guarded control stack data access.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edhsr_fieldset_0_gcs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_EDHSR_fieldset_0_Reserved">Bits \[39:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edhsr_fieldset_0_wpt">WPT, bits \[23:18\]</span>  
Watchpoint number. When EDHSR.WPTV is 1, holds the index of a watchpoint that triggered the Watchpoint debug event.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_edhsr_fieldset_0_wptv">WPTV, bit \[17\]</span>  
Watchpoint number valid.

| **WPTV** | **Meaning**                                                                                               | **Applies when**                       |
|----------|-----------------------------------------------------------------------------------------------------------|----------------------------------------|
| `'0'`    | EDHSR.WPT field is not valid, and holds an <span class="small">UNKNOWN</span> value.                      | When FEAT_Debugv8p9 is not implemented |
| `'1'`    | EDHSR.WPT field is valid, and holds the number of a watchpoint that triggered the Watchpoint debug event. |                                        |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, the value 0 is not permitted.

When a Watchpoint debug event is triggered by a watchpoint match:

- If FEAT_Debugv8p9 is implemented or the PE sets any of FnV, FnP, or WPF to 1, then the PE sets WPTV to 1.
- If the address recorded in EDWAR is not within the naturally-aligned block of memory containing the watchpointed address, then the PE sets WPTV to 1.
- Otherwise, the PE sets WPTV to an <span class="small">IMPLEMENTATION DEFINED</span> value, 0 or 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_edhsr_fieldset_0_wpf">WPF, bit \[16\]</span>  
Watchpoint might be false-positive.

| **WPF** | **Meaning**                                                                                              | **Applies when**                                        |
|---------|----------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| `'0'`   | The watchpoint matched an address or address range that was accessed by the instruction.                 |                                                         |
| `'1'`   | The watchpoint matched an address or address range that might not have been accessed by the instruction. | When FEAT_SVE is implemented or FEAT_SME is implemented |

Arm strongly recommends that this bit is set to 0, other than when one of the following instructions might generate a watchpoint match for an address or address range that the instruction does not access:

- An SVE contiguous vector load/store instruction, when the PE is in Streaming SVE mode.
- An SME load/store instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_edhsr_fieldset_0_fnp">FnP, bit \[15\]</span>  
<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> not Precise.

| **FnP** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | **Applies when**                                        |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| `'0'`   | If the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> is valid, it holds the virtual address of an access or sequence of contiguous accesses that triggered the Watchpoint debug event.                                                                                  |                                                         |
| `'1'`   | If the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> is valid, it holds any virtual address within the smallest implemented translation granule that contains the virtual address of an access or set of contiguous accesses that triggered the Watchpoint debug event. | When FEAT_SME is implemented or FEAT_SVE is implemented |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[14\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edhsr_fieldset_0_vncr">VNCR, bit \[13\]</span>  
<span id="field_ext_edhsr_fieldset_0_vncr_vncr">When FEAT_Debugv8p9 is implemented:</span>  
<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2">VNCR_EL2</a> access. Indicates that the Watchpoint debug event came from use of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2">VNCR_EL2</a> register by EL1 code.

| **VNCR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | **Applies when**             |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| `'0'`    | The Watchpoint debug event was not generated by the use of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2">VNCR_EL2</a> by EL1 code. |                              |
| `'1'`    | The Watchpoint debug event was generated by the use of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-226-VNCR-EL2--Virtual-Nested-Control-Register?lang=en#reg_aarch64_vncr_el2">VNCR_EL2</a> by EL1 code.     | When FEAT_NV2 is implemented |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edhsr_fieldset_0_vncr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[12:11\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edhsr_fieldset_0_fnv">FnV, bit \[10\]</span>  
<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> not Valid.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | **Applies when**                                        |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> is valid.                                                            |                                                         |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. | When FEAT_SME is implemented or FEAT_SVE is implemented |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[9\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edhsr_fieldset_0_cm">CM, bit \[8\]</span>  
<span id="field_ext_edhsr_fieldset_0_cm_cm">When FEAT_Debugv8p9 is implemented:</span>  
Cache maintenance. Indicates whether the Watchpoint debug event came from a cache maintenance instruction.

| **CM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | The Watchpoint debug event was not generated by the execution of one of the System instructions identified in the description of value 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'1'`  | The Watchpoint debug event was generated by the execution of a cache maintenance instruction. The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a> instructions are not cache maintenance instructions, and therefore do not cause this field to be set to 1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edhsr_fieldset_0_cm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[7\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edhsr_fieldset_0_wnr">WnR, bit \[6\]</span>  
<span id="field_ext_edhsr_fieldset_0_wnr_wnr">When FEAT_Debugv8p9 is implemented:</span>  
Write not Read. Indicates whether the Watchpoint debug event was caused by an instruction writing to a memory location, or by an instruction reading from a memory location.

| **WnR** | **Meaning**                                                                     |
|---------|---------------------------------------------------------------------------------|
| `'0'`   | Watchpoint debug event caused by an instruction reading from a memory location. |
| `'1'`   | Watchpoint debug event caused by an instruction writing to a memory location.   |

For Watchpoint debug events on cache maintenance instructions, this field is set to 1.

For Watchpoint debug events from an atomic instruction, this field is set to 0 if a read of the location would have generated the Watchpoint debug event, otherwise it is set to 1.

If multiple watchpoints match on the same access, it is <span class="small">UNPREDICTABLE</span> which watchpoint generates the Watchpoint debug event.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edhsr_fieldset_0_wnr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[5:0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing EDHSR

EDHSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x038`    | EDHSR        |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
