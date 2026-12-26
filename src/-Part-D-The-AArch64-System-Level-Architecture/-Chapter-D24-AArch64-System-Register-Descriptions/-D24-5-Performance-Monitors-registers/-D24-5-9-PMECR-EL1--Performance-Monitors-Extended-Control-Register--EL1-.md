##### ​D24.5.9
PMECR_EL1, Performance Monitors Extended Control Register
(EL1)

##### D24.5.9 PMECR_EL1, Performance Monitors Extended Control Register (EL1)

The PMECR_EL1 characteristics are:

Purpose  
Provides EL1 configuration options for the Performance Monitors.

<!-- -->

Configuration  
This register is present only when (FEAT_EBEP is implemented or FEAT_PMUv3_SS is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to PMECR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMECR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmecr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af3f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af3f" />

</div>

<span id="field_aarch64_pmecr_el1_fieldset_0_reserved">Bits \[63:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmecr_el1_fieldset_0_sse">SSE, bits \[4:3\]</span>  
<span id="field_aarch64_pmecr_el1_fieldset_0_sse_sse">When FEAT_PMUv3_SS is implemented:</span>  
Snapshot Enable. Controls the generation of Capture events.

| **SSE** | **Meaning**                                |
|---------|--------------------------------------------|
| `'00'`  | Capture events are disabled.               |
| `'10'`  | Capture events are enabled and prohibited. |
| `'11'`  | Capture events are enabled and allowed.    |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset:
  - When the highest implemented Exception level is EL1, this field resets to `'00'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmecr_el1_fieldset_0_sse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmecr_el1_fieldset_0_kpme">KPME, bit \[2\]</span>  
<span id="field_aarch64_pmecr_el1_fieldset_0_kpme_kpme">When FEAT_EBEP is implemented:</span>  
Local (Kernel) PMU Exception Enable. Enables PMU Profiling exceptions taken to the current Exception level.

| **KPME** | **Meaning**                                                                                   |
|----------|-----------------------------------------------------------------------------------------------|
| `'0'`    | PMU Profiling exceptions taken to the current Exception level are disabled.                   |
| `'1'`    | PMU Profiling exceptions taken to the current Exception level are not affected by this field. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmecr_el1_fieldset_0_kpme_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmecr_el1_fieldset_0_pmee">PMEE, bits \[1:0\]</span>  
<span id="field_aarch64_pmecr_el1_fieldset_0_pmee_pmee">When FEAT_EBEP is implemented:</span>  
Performance Monitors Exception Enable. Controls the generation of the **PMUIRQ** signal and the PMU Profiling exception at EL0 and EL1.

| **PMEE** | **Meaning**                                                                                       |
|----------|---------------------------------------------------------------------------------------------------|
| `'00'`   | The **PMUIRQ** signal is asserted on a PMU overflow, and the PMU Profiling exception is disabled. |
| `'11'`   | The **PMUIRQ** signal is deasserted, and the PMU Profiling exception is enabled.                  |

All other values are reserved.

This field is ignored by the PE when any of the following are true:

- All of the following are true:
  - EL3 is implemented.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.PMEE != `'01'`.
- All of the following are true:
  - EL2 is implemented and enabled in the current Security State.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.PMEE != `'01'`.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'00'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pmecr_el1_fieldset_0_pmee_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing PMECR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMECR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1110'` | `'101'` |

    if !((IsFeatureImplemented(FEAT_EBEP) || IsFeatureImplemented(FEAT_PMUv3_SS)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMECR_EL1 == '0') then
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
            X{64}(t) = DirectReadPMECR_EL1();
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
            X{64}(t) = DirectReadPMECR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMECR_EL1();
    end;

###### `MSR PMECR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1110'` | `'101'` |

    if !((IsFeatureImplemented(FEAT_EBEP) || IsFeatureImplemented(FEAT_PMUv3_SS)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMECR_EL1 == '0') then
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
            DirectWritePMECR_EL1(X{64}(t));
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
            DirectWritePMECR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePMECR_EL1(X{64}(t));
    end;
