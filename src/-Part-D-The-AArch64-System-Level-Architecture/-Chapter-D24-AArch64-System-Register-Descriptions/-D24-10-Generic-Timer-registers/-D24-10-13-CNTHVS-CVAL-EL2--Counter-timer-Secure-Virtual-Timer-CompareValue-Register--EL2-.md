##### ​D24.10.13 CNTHVS_CVAL_EL2, Counter-timer
Secure Virtual Timer CompareValue Register (EL2)

##### D24.10.13 CNTHVS_CVAL_EL2, Counter-timer Secure Virtual Timer CompareValue Register (EL2)

The CNTHVS_CVAL_EL2 characteristics are:

Purpose  
Holds the compare value for the Secure EL2 virtual timer.

<!-- -->

Configuration  
AArch64 System register CNTHVS_CVAL_EL2 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval">CNTHVS_CVAL[63:0]</a>.

This register is present only when FEAT_SEL2 is implemented, FEAT_VHE is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHVS_CVAL_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHVS_CVAL_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cnthvs_cval_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89aab?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89aab" />

</div>

<span id="field_aarch64_cnthvs_cval_el2_fieldset_0_comparevalue">CompareValue, bits \[63:0\]</span>  
Holds the Secure EL2 virtual timer CompareValue.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ENABLE is 1, and TimerConditionMet is TRUE for the Secure EL2 virtual timer, the timer condition is met and all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.IMASK is 0, an interrupt is generated.

TimerConditionMet is defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj">‘Operation of the CompareValue views of the timers’</a>.

The CompareValue view of the timer acts like a 64-bit upcounter timer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a> continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are <span class="small">RES0</span>.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHVS_CVAL_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTHVS_CVAL_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0100'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_VHE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !IsCurrentSecurityState(SS_Secure) then
            Undefined();
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if !IsCurrentSecurityState(SS_Secure) then
            Undefined();
        else
            X{64}(t) = DirectReadCNTHVS_CVAL_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().EEL2 == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadCNTHVS_CVAL_EL2();
        end;
    end;

###### `MSR CNTHVS_CVAL_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0100'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_VHE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !IsCurrentSecurityState(SS_Secure) then
            Undefined();
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if !IsCurrentSecurityState(SS_Secure) then
            Undefined();
        else
            DirectWriteCNTHVS_CVAL_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().EEL2 == '0' then
            Undefined();
        else
            DirectWriteCNTHVS_CVAL_EL2(X{64}(t));
        end;
    end;

###### `MRS <Xt>, CNTV_CVAL_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0011'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCNTV_CVAL_EL0();
        end;
    elsif EffectivelyAtEL0InHost() then
        if CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif IsCurrentSecurityState(SS_Secure) then
            X{64}(t) = DirectReadCNTHVS_CVAL_EL2();
        else
            X{64}(t) = DirectReadCNTHV_CVAL_EL2();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x168);
        else
            X{64}(t) = DirectReadCNTV_CVAL_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            X{64}(t) = DirectReadCNTHVS_CVAL_EL2();
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            X{64}(t) = DirectReadCNTHV_CVAL_EL2();
        else
            X{64}(t) = DirectReadCNTV_CVAL_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTV_CVAL_EL0();
    end;

###### `MSR CNTV_CVAL_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0011'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            DirectWriteCNTV_CVAL_EL0(X{64}(t));
        end;
    elsif EffectivelyAtEL0InHost() then
        if CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHVS_CVAL_EL2(X{64}(t));
        else
            DirectWriteCNTHV_CVAL_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x168) = X{64}(t);
        else
            DirectWriteCNTV_CVAL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHVS_CVAL_EL2(X{64}(t));
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHV_CVAL_EL2(X{64}(t));
        else
            DirectWriteCNTV_CVAL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTV_CVAL_EL0(X{64}(t));
    end;
