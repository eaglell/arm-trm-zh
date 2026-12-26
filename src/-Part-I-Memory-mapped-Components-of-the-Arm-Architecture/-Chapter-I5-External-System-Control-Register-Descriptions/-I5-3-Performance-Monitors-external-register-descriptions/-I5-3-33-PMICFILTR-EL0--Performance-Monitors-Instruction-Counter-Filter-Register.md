##### ​I5.3.33
PMICFILTR_EL0, Performance Monitors Instruction Counter Filter
Register

##### I5.3.33 PMICFILTR_EL0, Performance Monitors Instruction Counter Filter Register

The PMICFILTR_EL0 characteristics are:

Purpose  
Configures the Instruction Counter.

<!-- -->

Configuration  
External register PMICFILTR_EL0 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-13-PMICFILTR-EL0--Performance-Monitors-Instruction-Counter-Filter-Register?lang=en#reg_aarch64_pmicfiltr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-13-PMICFILTR-EL0--Performance-Monitors-Instruction-Counter-Filter-Register?lang=en#reg_aarch64_pmicfiltr_el0">PMICFILTR_EL0[63:0]</a>.

This register is present only when FEAT_PMUv3_ICNTR is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMICFILTR_EL0 are <span class="small">RES0</span>.

PMICFILTR_EL0 is in the Core power domain.

<!-- -->

Attributes  
PMICFILTR_EL0 is a 64-bit register.

###### Field descriptions

<div id="pmu_pmicfiltr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b291?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b291" />

</div>

<span id="field_pmu_pmicfiltr_el0_fieldset_0_reserved">Bits \[63:58\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_vs">VS, bits \[57:56\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_vs_vs">When FEAT_PMUv3_SME is implemented:</span>  
SVE mode filtering. Controls counting instructions in Streaming and Non-streaming SVE modes.

| **VS** | **Meaning**                                                    |
|--------|----------------------------------------------------------------|
| `'00'` | This mechanism has no effect on the filtering of instructions. |
| `'01'` | The PE does not count instructions in Streaming SVE mode.      |
| `'10'` | The PE does not count instructions in Non-streaming SVE mode.  |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_vs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_PMU_PMICFILTR_EL0_fieldset_0_Reserved">Bits \[55:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmicfiltr_el0_fieldset_0_p">P, bit \[31\]</span>  
EL1 filtering. Controls counting instructions in EL1.

| **P** | **Meaning**                                                |
|-------|------------------------------------------------------------|
| `'0'` | This mechanism has no effect on filtering of instructions. |
| `'1'` | The PE does not count instructions in EL1.                 |

If Secure and Non-secure states are implemented, then counting instructions in Non-secure EL1 is further controlled by PMICFILTR_EL0.NSK.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then counting instructions in Realm EL1 is further controlled by PMICFILTR_EL0.RLK.

If EL3 is implemented, then counting instructions at EL3 is further controlled by PMICFILTR_EL0.M.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_pmu_pmicfiltr_el0_fieldset_0_u">U, bit \[30\]</span>  
EL0 filtering. Controls counting instructions in EL0.

| **U** | **Meaning**                                                |
|-------|------------------------------------------------------------|
| `'0'` | This mechanism has no effect on filtering of instructions. |
| `'1'` | The PE does not count instructions in EL0.                 |

If Secure and Non-secure states are implemented, then counting instructions in Non-secure EL0 is further controlled by PMICFILTR_EL0.NSU.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then counting instructions in Realm EL0 is further controlled by PMICFILTR_EL0.RLU.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_nsk">NSK, bit \[29\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_nsk_nsk">When EL3 is implemented:</span>  
Non-secure EL1 filtering. Controls counting instructions in Non-secure EL1. If PMICFILTR_EL0.NSK is not equal to PMICFILTR_EL0.P, then the PE does not count instructions in Non-secure EL1. Otherwise, this mechanism has no effect on filtering of instructions in Non-secure EL1.

<table>
<thead>
<tr class="header">
<th><strong>NSK</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.P == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.P == 1, the PE does not count instructions in Non-secure EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.P == 0, the PE does not count instructions in Non-secure EL1.</p>
<p>When PMICFILTR_EL0.P == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_nsk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_nsu">NSU, bit \[28\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_nsu_nsu">When EL3 is implemented:</span>  
Non-secure EL0 filtering. Controls counting instructions in Non-secure EL0. If PMICFILTR_EL0.NSU is not equal to PMICFILTR_EL0.U, then the PE does not count instructions in Non-secure EL0. Otherwise, this mechanism has no effect on filtering of instructions in Non-secure EL0.

<table>
<thead>
<tr class="header">
<th><strong>NSU</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.U == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.U == 1, the PE does not count instructions in Non-secure EL0.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.U == 0, the PE does not count instructions in Non-secure EL0.</p>
<p>When PMICFILTR_EL0.U == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_nsu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_nsh">NSH, bit \[27\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_nsh_nsh">When EL2 is implemented:</span>  
EL2 filtering. Controls counting instructions in EL2.

| **NSH** | **Meaning**                                                |
|---------|------------------------------------------------------------|
| `'0'`   | The PE does not count instructions in EL2.                 |
| `'1'`   | This mechanism has no effect on filtering of instructions. |

If EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is implemented, then counting instructions in Secure EL2 is further controlled by PMICFILTR_EL0.SH.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then counting instructions in Realm EL2 is further controlled by PMICFILTR_EL0.RLH.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_nsh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_m">M, bit \[26\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_m_m">When EL3 is implemented:</span>  
EL3 filtering. Controls counting instructions in EL3. If PMICFILTR_EL0.M is not equal to PMICFILTR_EL0.P, then the PE does not count instructions in EL3. Otherwise, this mechanism has no effect on filtering of instructions in EL3.

<table>
<thead>
<tr class="header">
<th><strong>M</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.P == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.P == 1, the PE does not count instructions in EL3.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.P == 0, the PE does not count instructions in EL3.</p>
<p>When PMICFILTR_EL0.P == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[25\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_sh">SH, bit \[24\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_sh_sh">When EL3 is implemented and FEAT_SEL2 is implemented:</span>  
Secure EL2 filtering. Controls counting instructions in Secure EL2. If PMICFILTR_EL0.SH is equal to PMICFILTR_EL0.NSH, then the PE does not count instructions in Secure EL2. Otherwise, this mechanism has no effect on filtering of instructions in Secure EL2.

<table>
<thead>
<tr class="header">
<th><strong>SH</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.NSH == 0, the PE does not count instructions in Secure EL2.</p>
<p>When PMICFILTR_EL0.NSH == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.NSH == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.NSH == 1, the PE does not count instructions in Secure EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When Secure EL2 is not implemented, access to this field is <span class="small">RES0</span>.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_sh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[23\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_rlk">RLK, bit \[22\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_rlk_rlk">When FEAT_RME is implemented:</span>  
Realm EL1 filtering. Controls counting instructions in Realm EL1. If PMICFILTR_EL0.RLK is not equal to PMICFILTR_EL0.P, then the PE does not count instructions in Realm EL1. Otherwise, this mechanism has no effect on filtering of instructions in Realm EL1.

<table>
<thead>
<tr class="header">
<th><strong>RLK</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.P == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.P == 1, the PE does not count instructions in Realm EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.P == 0, the PE does not count instructions in Realm EL1.</p>
<p>When PMICFILTR_EL0.P == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_rlk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_rlu">RLU, bit \[21\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_rlu_rlu">When FEAT_RME is implemented:</span>  
Realm EL0 filtering. Controls counting instructions in Realm EL0. If PMICFILTR_EL0.RLU is not equal to PMICFILTR_EL0.U, then the PE does not count instructions in Realm EL0. Otherwise, this mechanism has no effect on filtering of instructions in Realm EL0.

<table>
<thead>
<tr class="header">
<th><strong>RLU</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.U == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.U == 1, the PE does not count instructions in Realm EL0.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.U == 0, the PE does not count instructions in Realm EL0.</p>
<p>When PMICFILTR_EL0.U == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_rlu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmicfiltr_el0_fieldset_0_rlh">RLH, bit \[20\]</span>  
<span id="field_pmu_pmicfiltr_el0_fieldset_0_rlh_rlh">When FEAT_RME is implemented:</span>  
Realm EL2 filtering. Controls counting instructions in Realm EL2. If PMICFILTR_EL0.RLH is equal to PMICFILTR_EL0.NSH, then the PE does not count instructions in Realm EL2. Otherwise, this mechanism has no effect on filtering of instructions in Realm EL2.

<table>
<thead>
<tr class="header">
<th><strong>RLH</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When PMICFILTR_EL0.NSH == 0, the PE does not count instructions in Realm EL2.</p>
<p>When PMICFILTR_EL0.NSH == 1, this mechanism has no effect on filtering of instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMICFILTR_EL0.NSH == 0, this mechanism has no effect on filtering of instructions.</p>
<p>When PMICFILTR_EL0.NSH == 1, the PE does not count instructions in Realm EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmicfiltr_el0_fieldset_0_rlh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[19:16\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmicfiltr_el0_fieldset_0_evtcount">evtCount, bits \[15:0\]</span>  
Event to count.

Reads as `0x0008`.

Access to this field is RO.

###### Accessing PMICFILTR_EL0

Accesses to this register use the following encodings:

**When FEAT_PMUv3_EXT32 is implemented**

\[31:0\] Accessible at offset `0x480` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.

**When FEAT_PMUv3_EXT64 is implemented**

\[63:0\] Accessible at offset `0x500` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

**When FEAT_PMUv3_EXT32 is implemented**

\[63:32\] Accessible at offset `0xA80` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
