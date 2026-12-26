##### ​D24.5.28
PMZR_EL0, Performance Monitors Zero with Mask

##### D24.5.28 PMZR_EL0, Performance Monitors Zero with Mask

The PMZR_EL0 characteristics are:

Purpose  
Zero the set of counters specified by the mask written to PMZR_EL0.

<!-- -->

Configuration  
AArch64 System register PMZR_EL0 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-61-PMZR-EL0--Performance-Monitors-Zero-with-Mask?lang=en#reg_pmu_pmzr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-61-PMZR-EL0--Performance-Monitors-Zero-with-Mask?lang=en#reg_pmu_pmzr_el0">PMZR_EL0[63:0]</a> when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p9 is implemented.

This register is present only when FEAT_PMUv3p9 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMZR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMZR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmzr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b015?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b015" />

</div>

<span id="field_aarch64_pmzr_el0_fieldset_0_reserved">Bits \[63:33\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pmzr_el0_fieldset_0_f0">F0, bit \[32\]</span>  
<span id="field_aarch64_pmzr_el0_fieldset_0_f0_f0">When FEAT_PMUv3_ICNTR is implemented:</span>  
Zero <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a>.

| **F0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Write is ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `'1'`  | Set <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a> to zero. |

Accessing this field has the following behavior:

- Access to this field is RAZ/WI if all of the following are true:
  - EL3 is implemented.
  - PSTATE.EL != EL3.
  - MDCR_EL3.EnPM2 == `'0'`.
- Access to this field is RAZ/WI if all of the following are true:
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == `'0'` or PMUACR_EL1.F0 == `'0'`.
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_FGT2 is implemented.
  - EL2Enabled().
  - PSTATE.EL IN {EL1, EL0}.
  - HCR_EL2.\[E2H,TGE\] != `'11'`.
  - (EL3 is implemented and SCR_EL3.FGTEn2 == `'0'`) or HDFGWTR2_EL2.nPMICNTR_EL0 == `'0'`.
- Access to this field is RAZ/WI if all of the following are true:
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.IR == `'1'`.
- Otherwise, access to this field is WO/RAZ.

<span id="field_aarch64_pmzr_el0_fieldset_0_f0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmzr_el0_fieldset_0_c">C, bit \[31\]</span>  
Zero <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a>.

| **C** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'` | Write is ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'1'` | Set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a> to zero. |

Accessing this field has the following behavior:

- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == `'1'`.
  - PMUACR_EL1.C == `'0'`.
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.\[UEN,CR\] == `'11'`.
- Otherwise, access to this field is WO/RAZ.

<!-- -->

<span id="field_aarch64_pmzr_el0_fieldset_0_pm">P\<m\>, bit \[m\], for m = 30 to 0</span>  
Zero <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a>.

| **P\<m\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | Write is ignored.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'1'`      | Set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-10-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch64_pmevcntrn_el0">PMEVCNTR&lt;m&gt;_EL0</a> to zero. |

Accessing this field has the following behavior:

- When m \>= GetNumEventCountersAccessible(), access to this field is RAZ/WI.
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.UEN == `'1'`.
  - PMUACR_EL1.P\<m\> == `'0'`.
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_PMUv3p9 is implemented.
  - EL0 is the current Exception level.
  - PMUSERENR_EL0.\[UEN,ER\] == `'11'`.
- Otherwise, access to this field is WO/RAZ.

###### Accessing PMZR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MSR PMZR_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1001'` | `'1101'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_PMUv3p9) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMZR_EL0 == '0') then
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
            SysRegZeroPMUCounters(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMZR_EL0 == '0') then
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
            SysRegZeroPMUCounters(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            SysRegZeroPMUCounters(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        SysRegZeroPMUCounters(X{64}(t));
    end;
