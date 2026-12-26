##### ​G8.3.37
TRFCR, Trace Filter Control Register

##### G8.3.37 TRFCR, Trace Filter Control Register

The TRFCR characteristics are:

Purpose  
Provides EL1 controls for Trace.

<!-- -->

Configuration  
AArch32 System register TRFCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1">TRFCR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented and FEAT_TRF is implemented. Otherwise, direct accesses to TRFCR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRFCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_trfcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac67?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac67" />

</div>

<span id="field_aarch32_trfcr_fieldset_0_reserved">Bits \[31:7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_trfcr_fieldset_0_ts">TS, bits \[6:5\]</span>  
Timestamp Control. Controls which timebase is used for trace timestamps.

<table>
<thead>
<tr class="header">
<th><strong>TS</strong></th>
<th><strong>Meaning</strong></th>
<th><strong>Applies when</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'01'</code></p></td>
<td><p>Virtual timestamp. The traced timestamp is the physical counter value minus the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-26-CNTVOFF--Counter-timer-Virtual-Offset-register?lang=en#reg_aarch32_cntvoff">CNTVOFF</a>.</p></td>
<td></td>
</tr>
<tr class="even">
<td><p><code>'10'</code></p></td>
<td><p>Guest physical timestamp. The traced timestamp is the physical counter value minus a physical offset. If any of the following are true, the physical offset is zero, otherwise the physical offset is the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-21-CNTPOFF-EL2--Counter-timer-Physical-Offset-Register?lang=en#reg_aarch64_cntpoff_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-21-CNTPOFF-EL2--Counter-timer-Physical-Offset-Register?lang=en#reg_aarch64_cntpoff_el2">CNTPOFF_EL2</a>:</p>
<ul>
<li>EL3 is implemented and is using AArch32.</li>
<li>EL3 is implemented, using AArch64, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.ECVEn is 0.</li>
<li>EL2 is using AArch32.</li>
<li>EL2 is using AArch64 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-2-CNTHCTL-EL2--Counter-timer-Hypervisor-Control-Register?lang=en#reg_aarch64_cnthctl_el2">CNTHCTL_EL2</a>.ECV is 0.</li>
<li>FEAT_ECV_POFF is not implemented.</li>
</ul></td>
<td><p>When FEAT_ECV is implemented</p></td>
</tr>
<tr class="odd">
<td><p><code>'11'</code></p></td>
<td><p>Physical timestamp. The traced timestamp is the physical counter value.</p></td>
<td></td>
</tr>
</tbody>
</table>

All other values are reserved.

This field is ignored by the PE when any of the following are true:

- EL2 is implemented and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-33-HTRFCR--Hyp-Trace-Filter-Control-Register?lang=en#reg_aarch32_htrfcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-33-HTRFCR--Hyp-Trace-Filter-Control-Register?lang=en#reg_aarch32_htrfcr">HTRFCR</a>.TS != `'00'`.
- `SelfHostedTraceEnabled()` == FALSE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch32_TRFCR_fieldset_0_Reserved">Bits \[4:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_trfcr_fieldset_0_e1tre">E1TRE, bit \[1\]</span>  
EL1 Trace Enable.

| **E1TRE** | **Meaning**                         |
|-----------|-------------------------------------|
| `'0'`     | Tracing is prohibited in PL1 modes. |
| `'1'`     | Tracing is allowed in PL1 modes.    |

This field is ignored if `SelfHostedTraceEnabled`() == FALSE.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_trfcr_fieldset_0_e0tre">E0TRE, bit \[0\]</span>  
EL0 Trace Enable.

| **E0TRE** | **Meaning**                   |
|-----------|-------------------------------|
| `'0'`     | Tracing is prohibited at EL0. |
| `'1'`     | Tracing is allowed at EL0.    |

This field is ignored if any of the following are true:

- `SelfHostedTraceEnabled`() == FALSE.
- EL2 is implemented and enabled in the current security state and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE == 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing TRFCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0010'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_TRF)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TTRF == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TTRF == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            R(t) = DirectReadTRFCR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            R(t) = DirectReadTRFCR();
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
            AArch32_TakeMonitorTrapException();
        else
            R(t) = DirectReadTRFCR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0010'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_TRF)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TTRF == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TTRF == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            DirectWriteTRFCR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x03);
            end;
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SDCR().TTRF == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch32_TakeMonitorTrapException();
            end;
        else
            DirectWriteTRFCR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.M != M32_Monitor && SDCR().TTRF == '1' then
            AArch32_TakeMonitorTrapException();
        else
            DirectWriteTRFCR(R(t));
        end;
    end;
