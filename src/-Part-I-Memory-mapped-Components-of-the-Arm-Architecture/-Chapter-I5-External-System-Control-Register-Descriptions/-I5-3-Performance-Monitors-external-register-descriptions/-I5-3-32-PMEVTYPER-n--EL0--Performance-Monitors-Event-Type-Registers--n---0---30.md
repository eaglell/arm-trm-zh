##### ​I5.3.32
PMEVTYPER<n>_EL0, Performance Monitors Event Type
Registers, n = 0 - 30

##### I5.3.32 PMEVTYPER\<n\>\_EL0, Performance Monitors Event Type Registers, n = 0 - 30

The PMEVTYPER\<n\>\_EL0 characteristics are:

Purpose  
Configures event counter n, where n is 0 to 30.

<!-- -->

Configuration  
External register PMEVTYPER\<n\>\_EL0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0[31:0]</a>.

External register PMEVTYPER\<n\>\_EL0 bits \[63:32\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0[63:32]</a> when FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented, or FEAT_PMUv3_EXT64 is implemented.

External register PMEVTYPER\<n\>\_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-11-PMEVTYPER-n---Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch32_pmevtypern" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-11-PMEVTYPER-n---Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch32_pmevtypern">PMEVTYPER&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMEVTYPER\<n\>\_EL0 are <span class="small">RES0</span>.

PMEVTYPER\<n\>\_EL0 is in the Core power domain.

If event counter n is not implemented:

- When `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalPMUAccess()`, accesses are <span class="small">RES0</span>.
- Otherwise, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether accesses to this register are <span class="small">RES0</span> or generate an error response.

<!-- -->

Attributes  
PMEVTYPER\<n\>\_EL0 is a 64-bit register.

###### Field descriptions

<div id="pmu_pmevtypern_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a643?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a643" />

</div>

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_tc">TC, bits \[63:61\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_tc_tc">When FEAT_PMUv3_TH is implemented, (FEAT_PMUv3_EDGE is not implemented or PMU.PMEVTYPER\<n\>\_EL0.TE == `'0'`), and (FEAT_PMUv3_TH2 is not implemented, or n is even, or PMU.PMEVTYPER\<n\>\_EL0.TLC IN {`'0x'`}):</span>  
Threshold Control. Defines the threshold function. In the description of this field:

- V<sub>B</sub>\[n\] is the value the event specified by PMEVTYPER\<n\>\_EL0 would increment event counter n by on a processor cycle if the threshold function is disabled.
- For odd values of n, V\[n-1\] is the value that event counter n-1 increments by on the same processor cycle. V\[n-1\] is the result of applying the threshold and edge functions on event counter n-1. If event counter n-1 is disabled, then V\[n-1\] is zero. V\[n-1\] is not defined for even values of n.
- TH\[n\] is the value of PMEVTYPER\<n\>\_EL0.TH.

| **TC**  | **Meaning**                                                                                                                                              |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'000'` | Not-equal. The counter increments by V<sub>B</sub>\[n\] on each processor cycle when V<sub>B</sub>\[n\] is not equal to TH\[n\].                         |
| `'001'` | Not-equal, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>\[n\] is not equal to TH\[n\].                                   |
| `'010'` | Equals. The counter increments by V<sub>B</sub>\[n\] on each processor cycle when V<sub>B</sub>\[n\] is equal to TH\[n\].                                |
| `'011'` | Equals, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>\[n\] is equal to TH\[n\].                                          |
| `'100'` | Greater-than-or-equal. The counter increments by V<sub>B</sub>\[n\] on each processor cycle when V<sub>B</sub>\[n\] is greater than or equal to TH\[n\]. |
| `'101'` | Greater-than-or-equal, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>\[n\] is greater than or equal to TH\[n\].           |
| `'110'` | Less-than. The counter increments by V<sub>B</sub>\[n\] on each processor cycle when V<sub>B</sub>\[n\] is less than TH\[n\].                            |
| `'111'` | Less-than, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>\[n\] is less than TH\[n\].                                      |

Comparisons treat V<sub>B</sub>\[n\] and TH\[n\] as unsigned integer values.

On each processor cycle when the condition specified by PMEVTYPER\<n\>\_EL0.TC\[2:1\] is true:

- If PMEVTYPER\<n\>\_EL0.TC\[0\] is 0, then the counter increments by V<sub>B</sub>\[n\].
- If PMEVTYPER\<n\>\_EL0.TC\[0\] is 1, then the counter increments by 1.

On each processor cycle when the condition specified by PMEVTYPER\<n\>\_EL0.TC\[2:1\] is false:

- If FEAT_PMUv3_TH2 is implemented, n is odd, and PMEVTYPER\<n\>\_EL0.TLC is `'01'`, then the counter increments by V\[n-1\].
- Otherwise, the counter does not increment.

If PMEVTYPER\<n\>\_EL0.{TC, TLC, TH} are zero, then the threshold function is disabled.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'000'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_PMU_PMEVTYPERn_EL0_fieldset_0_TC_TC">When FEAT_PMUv3_TH2 is implemented, PMU.PMEVTYPER\<n\>\_EL0.TE == `'0'`, n is odd, and PMU.PMEVTYPER\<n\>\_EL0.TLC == `'10'`:</span>  
Threshold Control. Defines the threshold function. In the description of this field:

- V<sub>B</sub>\[n\] is the value the event specified by PMEVTYPER\<n\>\_EL0 would increment event counter n by on a processor cycle if the threshold function is disabled.
- V\[n-1\] is the value that event counter n-1 increments by on the same processor cycle. V\[n-1\] is the result of applying the threshold and edge functions on event counter n-1. If event counter n-1 is disabled, then V\[n-1\] is zero.
- TH\[n\] is the value of PMEVTYPER\<n\>\_EL0.TH.

| **TC**  | **Meaning**                                                                                                                                    |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------|
| `'000'` | Not-equal. The counter increments by V\[n-1\] on each processor cycle when V<sub>B</sub>\[n\] is not equal to TH\[n\].                         |
| `'010'` | Equals. The counter increments by V\[n-1\] on each processor cycle when V<sub>B</sub>\[n\] is equal to TH\[n\].                                |
| `'100'` | Greater-than-or-equal. The counter increments by V\[n-1\] on each processor cycle when V<sub>B</sub>\[n\] is greater than or equal to TH\[n\]. |
| `'110'` | Less-than. The counter increments by V\[n-1\] on each processor cycle when V<sub>B</sub>\[n\] is less than TH\[n\].                            |

All other values are reserved.

Comparisons treat V<sub>B</sub>\[n\] and TH\[n\] as unsigned integer values.

On each processor cycle when the condition specified by PMEVTYPER\<n\>\_EL0.TC is true, the counter increments by V\[n-1\].

On each processor cycle when the condition specified by PMEVTYPER\<n\>\_EL0.TC is false, the counter does not increment.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'000'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When FEAT_PMUv3_EDGE is implemented and PMU.PMEVTYPER\<n\>\_EL0.TE == `'1'`:  
Threshold Control. Defines the threshold function. In the description of this field:

- V<sub>B</sub>\[n\] is the value the event specified by PMEVTYPER\<n\>\_EL0 would increment event counter n by on a processor cycle if the threshold function is disabled.
- For odd values of n, V\[n-1\] is the value that event counter n-1 increments by on the same processor cycle. V\[n-1\] is the result of applying the threshold and edge functions on event counter n-1. If event counter n-1 is disabled, then V\[n-1\] is zero. V\[n-1\] is not defined for even values of n.
- TH\[n\] is the value of PMEVTYPER\<n\>\_EL0.TH.

<table>
<thead>
<tr class="header">
<th><strong>TC</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'001'</code></p></td>
<td><p>Equal to not-equal. The counter increments on each processor cycle when V<sub>B</sub>[n] is not equal to TH[n] and V<sub>B</sub>[n] was equal to TH[n] on the previous processor cycle.</p></td>
</tr>
<tr class="even">
<td><p><code>'010'</code></p></td>
<td><p>Equal to/from not-equal. The counter increments on each processor cycle when either:</p>
<ul>
<li>V<sub>B</sub>[n] is not equal to TH[n] and V<sub>B</sub>[n] was equal to TH[n] on the previous processor cycle.</li>
<li>V<sub>B</sub>[n] is equal to TH[n] and V<sub>B</sub>[n] was not equal to TH[n] on the previous processor cycle.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'011'</code></p></td>
<td><p>Not-equal to equal. The counter increments on each processor cycle when V<sub>B</sub>[n] is equal to TH[n] and V<sub>B</sub>[n] was not equal to TH[n] on the previous processor cycle.</p></td>
</tr>
<tr class="even">
<td><p><code>'101'</code></p></td>
<td><p>Less-than to greater-than-or-equal. The counter increments on each processor cycle when V<sub>B</sub>[n] is greater than or equal to TH[n] and V<sub>B</sub>[n] was less than TH[n] on the previous processor cycle.</p></td>
</tr>
<tr class="odd">
<td><p><code>'110'</code></p></td>
<td><p>Less-than to/from greater-than-or-equal. The counter increments on each processor cycle when either:</p>
<ul>
<li>V<sub>B</sub>[n] is greater than or equal to TH[n] and V<sub>B</sub>[n] was less than TH[n] on the previous processor cycle.</li>
<li>V<sub>B</sub>[n] is less than TH[n] and V<sub>B</sub>[n] was greater than or equal to TH[n] on the previous processor cycle.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'111'</code></p></td>
<td><p>Greater-than-or-equal to less-than. The counter increments on each processor cycle when V<sub>B</sub>[n] is less than TH[n] and V<sub>B</sub>[n] was greater than or equal to TH[n] on the previous processor cycle.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

Comparisons treat V<sub>B</sub>\[n\] and TH\[n\] as unsigned integer values.

On each processor cycle when the condition specified by PMEVTYPER\<n\>\_EL0.TC is true:

- If FEAT_PMUv3_TH2 is implemented, n is odd, and PMEVTYPER\<n\>\_EL0.TLC is `'10'`, then the counter increments by V\[n-1\].
- Otherwise, the counter increments by 1.

On each processor cycle when the condition specified by PMEVTYPER\<n\>\_EL0.TC is false, the counter does not increment.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'000'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_tc_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_te">TE, bit \[60\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_te_te">When FEAT_PMUv3_EDGE is implemented:</span>  
Threshold Edge. Enables the edge condition. When PMEVTYPER\<n\>\_EL0.TE is 1, the event counter increments on cycles when the result of the threshold condition changes. See PMEVTYPER\<n\>\_EL0.TC for more information.

| **TE** | **Meaning**                        |
|--------|------------------------------------|
| `'0'`  | Threshold edge condition disabled. |
| `'1'`  | Threshold edge condition enabled.  |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_te_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmevtypern_el0_fieldset_0_reserved">Bits \[59:58\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_vs">VS, bits \[57:56\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_vs_vs">When FEAT_PMUv3_SME is implemented:</span>  
SVE mode filtering. Controls counting events in Streaming and Non-streaming SVE modes.

| **VS** | **Meaning**                                              |
|--------|----------------------------------------------------------|
| `'00'` | This mechanism has no effect on the filtering of events. |
| `'01'` | The PE does not count events in Streaming SVE mode.      |
| `'10'` | The PE does not count events in Non-streaming SVE mode.  |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_vs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_tlc">TLC, bits \[55:54\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_tlc_tlc">When FEAT_PMUv3_TH2 is implemented and n is odd:</span>  
Threshold Linking Control. Extends PMEVTYPER\<n\>\_EL0.TC with additional controls for event linking. See PMEVTYPER\<n\>\_EL0.TC.

| **TLC** | **Meaning**                                                                                                                                                                                                       |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`  | Threshold linking disabled.                                                                                                                                                                                       |
| `'01'`  | Threshold linking enabled. If the threshold condition described by PMEVTYPER\<n\>\_EL0.TC is false, the counter increments by V\[n-1\]. Otherwise, the counter increments as described by PMEVTYPER\<n\>\_EL0.TC. |
| `'10'`  | Threshold linking enabled. If the threshold condition described by PMEVTYPER\<n\>\_EL0.TC is true, the counter increments by V\[n-1\]. Otherwise, the counter does not increment.                                 |

All other values are reserved.

See PMEVTYPER\<n\>\_EL0.TC for more information

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_tlc_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_PMU_PMEVTYPERn_EL0_fieldset_0_Reserved">Bits \[53:44\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_th">TH, bits \[43:32\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_th_th">When FEAT_PMUv3_TH is implemented:</span>  
Threshold value. Provides the unsigned value for the threshold function defined by PMEVTYPER\<n\>\_EL0.TC.

If PMEVTYPER\<n\>\_EL0.{TC, TH} are both zero and either FEAT_PMUv3_TH2 is not implemented or PMEVTYPER\<n\>\_EL0.TLC is also zero, then the threshold function is disabled.

If PMU.PMMIR_EL1.THWIDTH is less than 12, then bits PMEVTYPER\<n\>\_EL0.TH\[11:UInt(PMU.PMMIR_EL1.THWIDTH)\] are <span class="small">RES0</span>. This accounts for the behavior when writing a value greater-than-or-equal-to 2<sup>UInt(PMU.PMMIR_EL1.THWIDTH)</sup>.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to the expression `0x000`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_th_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmevtypern_el0_fieldset_0_p">P, bit \[31\]</span>  
EL1 filtering. Controls counting events in EL1.

| **P** | **Meaning**                                          |
|-------|------------------------------------------------------|
| `'0'` | This mechanism has no effect on filtering of events. |
| `'1'` | The PE does not count events in EL1.                 |

If Secure and Non-secure states are implemented, then counting events in Non-secure EL1 is further controlled by PMEVTYPER\<n\>\_EL0.NSK.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then counting events in Realm EL1 is further controlled by PMEVTYPER\<n\>\_EL0.RLK.

If EL3 is implemented, then counting events at EL3 is further controlled by PMEVTYPER\<n\>\_EL0.M.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_pmu_pmevtypern_el0_fieldset_0_u">U, bit \[30\]</span>  
EL0 filtering. Controls counting events in EL0.

| **U** | **Meaning**                                          |
|-------|------------------------------------------------------|
| `'0'` | This mechanism has no effect on filtering of events. |
| `'1'` | The PE does not count events in EL0.                 |

If Secure and Non-secure states are implemented, then counting events in Non-secure EL0 is further controlled by PMEVTYPER\<n\>\_EL0.NSU.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then counting events in Realm EL0 is further controlled by PMEVTYPER\<n\>\_EL0.RLU.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_nsk">NSK, bit \[29\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_nsk_nsk">When EL3 is implemented:</span>  
Non-secure EL1 filtering. Controls counting events in Non-secure EL1. If PMEVTYPER\<n\>\_EL0.NSK is not equal to PMEVTYPER\<n\>\_EL0.P, then the PE does not count events in Non-secure EL1. Otherwise, this mechanism has no effect on filtering of events in Non-secure EL1.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.P == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.P == 1, the PE does not count events in Non-secure EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.P == 0, the PE does not count events in Non-secure EL1.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.P == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_nsk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_nsu">NSU, bit \[28\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_nsu_nsu">When EL3 is implemented:</span>  
Non-secure EL0 filtering. Controls counting events in Non-secure EL0. If PMEVTYPER\<n\>\_EL0.NSU is not equal to PMEVTYPER\<n\>\_EL0.U, then the PE does not count events in Non-secure EL0. Otherwise, this mechanism has no effect on filtering of events in Non-secure EL0.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.U == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.U == 1, the PE does not count events in Non-secure EL0.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.U == 0, the PE does not count events in Non-secure EL0.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.U == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_nsu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_nsh">NSH, bit \[27\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_nsh_nsh">When EL2 is implemented:</span>  
EL2 filtering. Controls counting events in EL2.

| **NSH** | **Meaning**                                          |
|---------|------------------------------------------------------|
| `'0'`   | The PE does not count events in EL2.                 |
| `'1'`   | This mechanism has no effect on filtering of events. |

If EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is implemented, then counting events in Secure EL2 is further controlled by PMEVTYPER\<n\>\_EL0.SH.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, then counting events in Realm EL2 is further controlled by PMEVTYPER\<n\>\_EL0.RLH.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_nsh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_m">M, bit \[26\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_m_m">When EL3 is implemented and FEAT_AA64 is implemented:</span>  
EL3 filtering. Controls counting events in EL3. If PMEVTYPER\<n\>\_EL0.M is not equal to PMEVTYPER\<n\>\_EL0.P, then the PE does not count events in EL3. Otherwise, this mechanism has no effect on filtering of events in EL3.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.P == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.P == 1, the PE does not count events in EL3.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.P == 0, the PE does not count events in EL3.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.P == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_mt">MT, bit \[25\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_mt_mt">When FEAT_MTPMU is implemented or an <span class="small">IMPLEMENTATION DEFINED</span> multi-threaded PMU extension is implemented:</span>  
Multithreading.

| **MT** | **Meaning**                                                                      |
|--------|----------------------------------------------------------------------------------|
| `'0'`  | Count events only on controlling PE.                                             |
| `'1'`  | Count events from any PE with the same affinity at level 1 and above as this PE. |

Unless otherwise stated:

- If the event counts PE cycles when a stall condition is true and a second condition is true, then the counter counts Processor cycles when the stall condition is true for all of these PEs, and the second condition is true for any of these PEs.
- If the event counts PE cycles when any other condition is true, then the counter counts Processor cycles when the condition is true for any of these PEs.
- Otherwise, the event counts by the sum of the count across all of these PEs.

For the stall events, the stall condition means the applicable condition described by the STALL, STALL_FRONTEND, or STALL_BACKEND event.

The second condition is any condition in addition to this.

For example, for the STALL_FRONTEND_L1I event, the stall condition is STALL_FRONTEND, and the second condition is when there is a demand instruction miss in the first level of instruction cache.

For the STALL, STALL_FRONTEND, and STALL_BACKEND events themselves, the second condition is the null TRUE condition.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-6-Multithreaded-implementations?lang=en#caciaggh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-6-Multithreaded-implementations?lang=en#caciaggh">‘Multithreaded implementations’</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-4-Cycle-event-counting/-D14-4-1-Cycle-event-counting-in-multithreaded-implementations?lang=en#cycle_event_counting_multithreaded_implementations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-4-Cycle-event-counting/-D14-4-1-Cycle-event-counting-in-multithreaded-implementations?lang=en#cycle_event_counting_multithreaded_implementations">‘Cycle event counting in multithreaded implementations’</a>.

From Armv8.6, the <span class="small">IMPLEMENTATION DEFINED</span> multi-threaded PMU extension is not permitted, meaning if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mtpmu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mtpmu">FEAT_MTPMU</a> is not implemented, this field is <span class="small">RES0</span>. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-81-ID-AA64DFR0-EL1--AArch64-Debug-Feature-Register-0?lang=en#reg_aarch64_id_aa64dfr0_el1">ID_AA64DFR0_EL1</a>.MTPMU.

This field is ignored by the PE and treated as zero when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mtpmu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_mtpmu">FEAT_MTPMU</a> is implemented and disabled.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_mt_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_sh">SH, bit \[24\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_sh_sh">When EL3 is implemented and FEAT_SEL2 is implemented:</span>  
Secure EL2 filtering. Controls counting events in Secure EL2. If PMEVTYPER\<n\>\_EL0.SH is equal to PMEVTYPER\<n\>\_EL0.NSH, then the PE does not count events in Secure EL2. Otherwise, this mechanism has no effect on filtering of events in Secure EL2.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 0, the PE does not count events in Secure EL2.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 1, the PE does not count events in Secure EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When Secure EL2 is not implemented, access to this field is <span class="small">RES0</span>.

<span id="field_pmu_pmevtypern_el0_fieldset_0_sh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[23\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_rlk">RLK, bit \[22\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_rlk_rlk">When FEAT_RME is implemented:</span>  
Realm EL1 filtering. Controls counting events in Realm EL1. If PMEVTYPER\<n\>\_EL0.RLK is not equal to PMEVTYPER\<n\>\_EL0.P, then the PE does not count events in Realm EL1. Otherwise, this mechanism has no effect on filtering of events in Realm EL1.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.P == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.P == 1, the PE does not count events in Realm EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.P == 0, the PE does not count events in Realm EL1.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.P == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_rlk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_rlu">RLU, bit \[21\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_rlu_rlu">When FEAT_RME is implemented:</span>  
Realm EL0 filtering. Controls counting events in Realm EL0. If PMEVTYPER\<n\>\_EL0.RLU is not equal to PMEVTYPER\<n\>\_EL0.U, then the PE does not count events in Realm EL0. Otherwise, this mechanism has no effect on filtering of events in Realm EL0.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.U == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.U == 1, the PE does not count events in Realm EL0.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.U == 0, the PE does not count events in Realm EL0.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.U == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_rlu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_rlh">RLH, bit \[20\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_rlh_rlh">When FEAT_RME is implemented:</span>  
Realm EL2 filtering. Controls counting events in Realm EL2. If PMEVTYPER\<n\>\_EL0.RLH is equal to PMEVTYPER\<n\>\_EL0.NSH, then the PE does not count events in Realm EL2. Otherwise, this mechanism has no effect on filtering of events in Realm EL2.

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
<td><p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 0, the PE does not count events in Realm EL2.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 1, this mechanism has no effect on filtering of events.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 0, this mechanism has no effect on filtering of events.</p>
<p>When PMEVTYPER&lt;n&gt;_EL0.NSH == 1, the PE does not count events in Realm EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_rlh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[19:16\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmevtypern_el0_fieldset_0_evtcount15_10">evtCount\[15:10\], bits \[15:10\]</span>  
<span id="field_pmu_pmevtypern_el0_fieldset_0_evtcount15_10_evtcount15_10">When FEAT_PMUv3p1 is implemented:</span>  
Extension to evtCount\[9:0\]. For more information, see evtCount\[9:0\].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_pmu_pmevtypern_el0_fieldset_0_evtcount15_10_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmevtypern_el0_fieldset_0_evtcount9_0">evtCount\[9:0\], bits \[9:0\]</span>  
Event to count.

The event number of the event that is counted by event counter PMU.PMEVCNTR\<n\>\_EL0.

The ranges of event numbers allocated to each type of event are shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj">‘Allocation of the PMU event number space’</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8">FEAT_PMUv3p8</a> is implemented and PMEVTYPER\<n\>\_EL0.evtCount is programmed to an event that is reserved or not supported by the PE, no events are counted and the value returned by a direct or external read of the PMEVTYPER\<n\>\_EL0.evtCount field is the value written to the field.

> #### Note
>
> Arm recommends this behavior for all implementations of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3">FEAT_PMUv3</a>.

Otherwise, if PMEVTYPER\<n\>\_EL0.evtCount is programmed to an event that is reserved or not supported by the PE, the behavior depends on the value written:

- For the range `0x0000` to `0x003F`, no events are counted and the value returned by a direct or external read of the PMEVTYPER\<n\>\_EL0.evtCount field is the value written to the field.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pmuv3p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pmuv3p1">FEAT_PMUv3p1</a> is implemented, for the range `0x4000` to `0x403F`, no events are counted and the value returned by a direct or external read of the PMEVTYPER\<n\>\_EL0.evtCount field is the value written to the field.
- For other values, it is <span class="small">UNPREDICTABLE</span> what event, if any, is counted and the value returned by a direct or external read of the PMEVTYPER\<n\>\_EL0.evtCount field is <span class="small">UNKNOWN</span>.

> #### Note
>
> <span class="small">UNPREDICTABLE</span> means the event must not expose privileged information.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMEVTYPER\<n\>\_EL0

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32">FEAT_PMUv3_EXT32</a> is implemented and any of the following apply, then bits \[63:32\] of this register are accessible at offset `0xA00` + (4\*n):

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3p8">FEAT_PMUv3p8</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_sme">FEAT_PMUv3_SME</a> is implemented.

Otherwise accesses at this offset are <span class="small">IMPLEMENTATION DEFINED</span>.

Accesses to this register use the following encodings:

**When FEAT_PMUv3_EXT64 is implemented**

\[63:0\] Accessible at offset `0x400 + (8 * n)` from the PMU block, where n = 0-30

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RW.

**When FEAT_PMUv3_EXT32 is implemented**

\[31:0\] Accessible at offset `0x400 + (4 * n)` from the PMU block, where n = 0-30

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are RAZ/WI.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.

**When FEAT_PMUv3_EXT32 is implemented and (FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented, or FEAT_PMUv3_SME is implemented)**

\[63:32\] Accessible at offset `0xA00 + (4 * n)` from the PMU block, where n = 0-30

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are RAZ/WI.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
