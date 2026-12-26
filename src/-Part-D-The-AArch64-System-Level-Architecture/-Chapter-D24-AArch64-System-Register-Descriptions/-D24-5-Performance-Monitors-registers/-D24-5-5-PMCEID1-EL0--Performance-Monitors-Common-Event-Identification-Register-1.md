##### ​D24.5.5
PMCEID1_EL0, Performance Monitors Common Event Identification
Register 1

##### D24.5.5 PMCEID1_EL0, Performance Monitors Common Event Identification Register 1

The PMCEID1_EL0 characteristics are:

Purpose  
Defines which Common architectural events and Common microarchitectural events are implemented, or counted, using PMU events in the ranges `0x0020` to `0x003F` and `0x4020` to `0x403F`.

For more information about the Common events and the use of the PMCEID\<n\>\_EL0 registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj">‘The PMU event number space and common events’</a>.

<!-- -->

Configuration  
AArch64 System register PMCEID1_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-4-PMCEID1--Performance-Monitors-Common-Event-Identification-register-1?lang=en#reg_aarch32_pmceid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-4-PMCEID1--Performance-Monitors-Common-Event-Identification-register-1?lang=en#reg_aarch32_pmceid1">PMCEID1[31:0]</a>.

AArch64 System register PMCEID1_EL0 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-6-PMCEID3--Performance-Monitors-Common-Event-Identification-register-3?lang=en#reg_aarch32_pmceid3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-6-PMCEID3--Performance-Monitors-Common-Event-Identification-register-3?lang=en#reg_aarch32_pmceid3">PMCEID3[31:0]</a>.

AArch64 System register PMCEID1_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-8-PMCEID1--Performance-Monitors-Common-Event-Identification-register-1?lang=en#reg_pmu_pmceid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-8-PMCEID1--Performance-Monitors-Common-Event-Identification-register-1?lang=en#reg_pmu_pmceid1">PMCEID1[31:0]</a>.

AArch64 System register PMCEID1_EL0 bits \[63:32\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-10-PMCEID3--Performance-Monitors-Common-Event-Identification-register-3?lang=en#reg_pmu_pmceid3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-10-PMCEID3--Performance-Monitors-Common-Event-Identification-register-3?lang=en#reg_pmu_pmceid3">PMCEID3[31:0]</a>.

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMCEID1_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMCEID1_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmceid1_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a24b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a24b" />

</div>

<span id="fieldset_aarch64_pmceid1_el0_fieldset_0_idhin">IDhi\<n\>, bit \[n+32\], for n = 31 to 0</span>  
<span id="field_aarch64_pmceid1_el0_fieldset_0_idhin_idhin">When FEAT_PMUv3p1 is implemented:</span>  
IDhi\[n\] corresponds to Common event (`0x4020` + n).

For each bit:

| **IDhi\<n\>** | **Meaning**                                          |
|---------------|------------------------------------------------------|
| `'0'`         | The Common event is not implemented, or not counted. |
| `'1'`         | The Common event is implemented.                     |

When the value of a bit in the field is 1, the corresponding Common event is implemented and counted.

> #### Note
>
> Arm recommends that if a Common event is never counted, the value of the corresponding bit is 0.

A bit that corresponds to a reserved event number is reserved. The value might be used in a future revision of the architecture to identify an additional Common event.

> #### Note
>
> Such an event might be added retrospectively to an earlier version of the PMU architecture, provided the event does not require any additional PMU features and has an event number that can be represented in the PMCEID\<n\>\_EL0 registers of that earlier version of the PMU architecture.

<span id="field_aarch64_pmceid1_el0_fieldset_0_idhin_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmceid1_el0_fieldset_0_idn">ID\<n\>, bit \[n\], for n = 31 to 0</span>  
ID\[n\] corresponds to Common event (`0x0020` + n).

For each bit:

| **ID\<n\>** | **Meaning**                                          |
|-------------|------------------------------------------------------|
| `'0'`       | The Common event is not implemented, or not counted. |
| `'1'`       | The Common event is implemented.                     |

When the value of a bit in the field is 1, the corresponding Common event is implemented and counted.

> #### Note
>
> Arm recommends that if a Common event is never counted, the value of the corresponding bit is 0.

A bit that corresponds to a reserved event number is reserved. The value might be used in a future revision of the architecture to identify an additional Common event.

> #### Note
>
> Such an event might be added retrospectively to an earlier version of the PMU architecture, provided the event does not require any additional PMU features and has an event number that can be represented in the PMCEID\<n\>\_EL0 registers of that earlier version of the PMU architecture.

###### Accessing PMCEID1_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMCEID1_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1001'` | `'1100'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().TID == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMCEIDn_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMCEID1_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMCEIDn_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMCEID1_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMCEID1_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMCEID1_EL0();
    end;
