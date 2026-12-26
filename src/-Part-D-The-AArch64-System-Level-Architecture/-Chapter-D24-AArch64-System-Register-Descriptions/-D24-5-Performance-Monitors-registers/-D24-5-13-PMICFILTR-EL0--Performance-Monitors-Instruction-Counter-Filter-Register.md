##### ​D24.5.13
PMICFILTR_EL0, Performance Monitors Instruction Counter Filter
Register

##### D24.5.13 PMICFILTR_EL0, Performance Monitors Instruction Counter Filter Register

The PMICFILTR_EL0 characteristics are:

Purpose  
Configures the Instruction Counter.

<!-- -->

Configuration  
AArch64 System register PMICFILTR_EL0 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-33-PMICFILTR-EL0--Performance-Monitors-Instruction-Counter-Filter-Register?lang=en#reg_pmu_pmicfiltr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-33-PMICFILTR-EL0--Performance-Monitors-Instruction-Counter-Filter-Register?lang=en#reg_pmu_pmicfiltr_el0">PMICFILTR_EL0[63:0]</a>.

This register is present only when FEAT_PMUv3_ICNTR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMICFILTR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMICFILTR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmicfiltr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a133?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a133" />

</div>

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_reserved">Bits \[63:58\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_vs">VS, bits \[57:56\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_vs_vs">When FEAT_PMUv3_SME is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_vs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_PMICFILTR_EL0_fieldset_0_Reserved">Bits \[55:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_p">P, bit \[31\]</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_u">U, bit \[30\]</span>  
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

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_nsk">NSK, bit \[29\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_nsk_nsk">When EL3 is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_nsk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_nsu">NSU, bit \[28\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_nsu_nsu">When EL3 is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_nsu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_nsh">NSH, bit \[27\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_nsh_nsh">When EL2 is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_nsh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_m">M, bit \[26\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_m_m">When EL3 is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_m_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[25\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_sh">SH, bit \[24\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_sh_sh">When EL3 is implemented and FEAT_SEL2 is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_sh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[23\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_rlk">RLK, bit \[22\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_rlk_rlk">When FEAT_RME is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_rlk_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_rlu">RLU, bit \[21\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_rlu_rlu">When FEAT_RME is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_rlu_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmicfiltr_el0_fieldset_0_rlh">RLH, bit \[20\]</span>  
<span id="field_aarch64_pmicfiltr_el0_fieldset_0_rlh_rlh">When FEAT_RME is implemented:</span>  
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

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_rlh_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[19:16\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmicfiltr_el0_fieldset_0_evtcount">evtCount, bits \[15:0\]</span>  
Event to count.

Reads as `0x0008`.

Access to this field is RO.

###### Accessing PMICFILTR_EL0

Permitted reads and writes of PMICFILTR_EL0 are RAZ/WI if all of the following are true:

- EL0 is the current Exception level.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-24-PMUACR-EL1--Performance-Monitors-User-Access-Control-Register?lang=en#reg_aarch64_pmuacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-24-PMUACR-EL1--Performance-Monitors-User-Access-Control-Register?lang=en#reg_aarch64_pmuacr_el1">PMUACR_EL1</a>.F0 is 0.

Permitted writes of PMICFILTR_EL0 are ignored if all of the following are true:

- EL0 is the current Exception level.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-25-PMUSERENR-EL0--Performance-Monitors-User-Enable-Register?lang=en#reg_aarch64_pmuserenr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-25-PMUSERENR-EL0--Performance-Monitors-User-Enable-Register?lang=en#reg_aarch64_pmuserenr_el0">PMUSERENR_EL0</a>.IR is 1.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMICFILTR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1001'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_PMUv3_ICNTR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if PMUSERENR_EL0().UEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMICFILTR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1' && PMUACR_EL1().F0 == '0' then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadPMICFILTR_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMICFILTR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMICFILTR_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMICFILTR_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMICFILTR_EL0();
    end;

###### `MSR PMICFILTR_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1001'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_PMUv3_ICNTR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if PMUSERENR_EL0().UEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMICFILTR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1' && (PMUACR_EL1().F0 == '0' || PMUSERENR_EL0().IR == '1') then
            return;
        else
            DirectWritePMICFILTR_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMICFILTR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMICFILTR_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMICFILTR_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePMICFILTR_EL0(X{64}(t));
    end;
