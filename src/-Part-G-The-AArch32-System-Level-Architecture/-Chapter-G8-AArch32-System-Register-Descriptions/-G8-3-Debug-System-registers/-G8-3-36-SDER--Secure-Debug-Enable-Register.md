##### ​G8.3.36
SDER, Secure Debug Enable Register

##### G8.3.36 SDER, Secure Debug Enable Register

The SDER characteristics are:

Purpose  
Controls invasive and non-invasive debug in the Secure EL0 mode.

<!-- -->

Configuration  
AArch32 System register SDER bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-29-SDER32-EL2--AArch32-Secure-Debug-Enable-Register?lang=en#reg_aarch64_sder32_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-29-SDER32-EL2--AArch32-Secure-Debug-Enable-Register?lang=en#reg_aarch64_sder32_el2">SDER32_EL2[31:0]</a> when EL2 is implemented and FEAT_SEL2 is implemented.

AArch32 System register SDER bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-30-SDER32-EL3--AArch32-Secure-Debug-Enable-Register?lang=en#reg_aarch64_sder32_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-30-SDER32-EL3--AArch32-Secure-Debug-Enable-Register?lang=en#reg_aarch64_sder32_el3">SDER32_EL3[31:0]</a> when EL3 is implemented.

This register is present only when (EL3 is implemented and FEAT_AA32EL3 is implemented) or (FEAT_AA32EL1 is implemented, Secure EL1 is implemented, and FEAT_Secure is implemented). Otherwise, direct accesses to SDER are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SDER is a 32-bit register.

###### Field descriptions

<div id="aarch32_sder_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af32?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af32" />

</div>

<span id="field_aarch32_sder_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sder_fieldset_0_suniden">SUNIDEN, bit \[1\]</span>  
Secure User Non-Invasive Debug Enable.

| **SUNIDEN** | **Meaning**                                                |
|-------------|------------------------------------------------------------|
| `'0'`       | This bit has no effect on non-invasive debug.              |
| `'1'`       | Non-invasive debug is allowed in Secure EL0 using AArch32. |

When EL3 or Secure EL1 is using AArch32, the forms of non-invasive debug affected by this control are:

- The PC Sample-based Profiling Extension. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension?lang=en#babjgbhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension?lang=en#babjgbhj">About the PC Sample-based Profiling Extension</a>.
- When `SelfHostedTraceEnabled()` == FALSE, processor trace.
- When EL3 is implemented, Performance Monitors.

When Secure EL1 is using AArch64, this bit has no effect.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="fieldset_aarch32_sder_fieldset_0_suiden">SUIDEN, bit \[0\]</span>  
<span id="field_aarch32_sder_fieldset_0_suiden_suiden">When EL3 is implemented:</span>  
Secure User Invasive Debug Enable.

| **SUIDEN** | **Meaning**                                                                   |
|------------|-------------------------------------------------------------------------------|
| `'0'`      | This bit does not affect the generation of debug exceptions at Secure EL0.    |
| `'1'`      | If EL3 or EL1 is using AArch32, debug exceptions from Secure EL0 are enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<span id="field_aarch32_sder_fieldset_0_suiden_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing SDER

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0001'` | `'001'`  |

    if !((HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3)) || (IsFeatureImplemented(FEAT_AA32EL1) && HaveELUsingSecurityState(EL1, SS_Secure) && IsFeatureImplemented(FEAT_Secure))) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif !IsCurrentSecurityState(SS_Secure) then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            R(t) = DirectReadSDER();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadSDER();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0001'` | `'001'`  |

    if !((HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3)) || (IsFeatureImplemented(FEAT_AA32EL1) && HaveELUsingSecurityState(EL1, SS_Secure) && IsFeatureImplemented(FEAT_Secure))) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif !IsCurrentSecurityState(SS_Secure) then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            DirectWriteSDER(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CP15SDISABLE2 == HIGH then
            Undefined();
        else
            DirectWriteSDER(R(t));
        end;
    end;
