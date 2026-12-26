##### ​D24.10.26
CNTV_CVAL_EL0, Counter-timer Virtual Timer CompareValue
Register

##### D24.10.26 CNTV_CVAL_EL0, Counter-timer Virtual Timer CompareValue Register

The CNTV_CVAL_EL0 characteristics are:

Purpose  
Holds the compare value for the virtual timer.

<!-- -->

Configuration  
AArch64 System register CNTV_CVAL_EL0 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-22-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue-register?lang=en#reg_aarch32_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-22-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue-register?lang=en#reg_aarch32_cntv_cval">CNTV_CVAL[63:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTV_CVAL_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTV_CVAL_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cntv_cval_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89878?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89878" />

</div>

<span id="field_aarch64_cntv_cval_el0_fieldset_0_comparevalue">CompareValue, bits \[63:0\]</span>  
Holds the EL1 virtual timer CompareValue.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0">CNTV_CTL_EL0</a>.ENABLE is 1, and TimerConditionMet is TRUE for the EL1 virtual timer, the timer condition is met and all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0">CNTV_CTL_EL0</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0">CNTV_CTL_EL0</a>.IMASK is 0, an interrupt is generated.

TimerConditionMet is defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj">‘Operation of the CompareValue views of the timers’</a>.

The CompareValue view of the timer acts like a 64-bit upcounter timer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-25-CNTV-CTL-EL0--Counter-timer-Virtual-Timer-Control-Register?lang=en#reg_aarch64_cntv_ctl_el0">CNTV_CTL_EL0</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a> continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are <span class="small">RES0</span>.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTV_CVAL_EL0

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `CNTV_CVAL_EL0` or `CNTV_CVAL_EL02` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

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

###### `When FEAT_VHE is implemented MRS <Xt>, CNTV_CVAL_EL02`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1110'` | `'0011'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            if EL2Enabled() && !ELIsInHost(EL0) && CNTHCTL_EL2().EL1NVVCT == '1' then
                AArch64_SystemAccessTrap(EL2, 0x18);
            else
                X{64}(t) = NVMem(0x168);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadCNTV_CVAL_EL0();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadCNTV_CVAL_EL0();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR CNTV_CVAL_EL02, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1110'` | `'0011'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            if EL2Enabled() && !ELIsInHost(EL0) && CNTHCTL_EL2().EL1NVVCT == '1' then
                AArch64_SystemAccessTrap(EL2, 0x18);
            else
                NVMem(0x168) = X{64}(t);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteCNTV_CVAL_EL0(X{64}(t));
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteCNTV_CVAL_EL0(X{64}(t));
        else
            Undefined();
        end;
    end;
