##### ​D24.10.4
CNTHP_CVAL_EL2, Counter-timer Physical Timer CompareValue
Register (EL2)

##### D24.10.4 CNTHP_CVAL_EL2, Counter-timer Physical Timer CompareValue Register (EL2)

The CNTHP_CVAL_EL2 characteristics are:

Purpose  
Holds the compare value for the EL2 physical timer.

<!-- -->

Configuration  
AArch64 System register CNTHP_CVAL_EL2 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-4-CNTHP-CVAL--Counter-timer-Hyp-Physical-CompareValue-register?lang=en#reg_aarch32_cnthp_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-4-CNTHP-CVAL--Counter-timer-Hyp-Physical-CompareValue-register?lang=en#reg_aarch32_cnthp_cval">CNTHP_CVAL[63:0]</a>.

This register is present only when (EL3 is implemented or (EL3 is not implemented, EL2 is implemented, and FEAT_SEL2 is not implemented)) and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHP_CVAL_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHP_CVAL_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cnthp_cval_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b9a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b9a" />

</div>

<span id="field_aarch64_cnthp_cval_el2_fieldset_0_comparevalue">CompareValue, bits \[63:0\]</span>  
Holds the EL2 physical timer CompareValue.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ENABLE is 1, and TimerConditionMet is TRUE for the EL2 physical timer, the timer condition is met and all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.IMASK is 0, an interrupt is generated.

TimerConditionMet is defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj">‘Operation of the CompareValue views of the timers’</a>.

The CompareValue view of the timer acts like a 64-bit upcounter timer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a> continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are <span class="small">RES0</span>.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHP_CVAL_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `CNTHP_CVAL_EL2` or `CNTP_CVAL_EL0` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTHP_CVAL_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0010'` | `'010'` |

    if !((HaveEL(EL3) || (!HaveEL(EL3) && HaveEL(EL2) && !IsFeatureImplemented(FEAT_SEL2))) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCNTHP_CVAL_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTHP_CVAL_EL2();
    end;

###### `MSR CNTHP_CVAL_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0010'` | `'010'` |

    if !((HaveEL(EL3) || (!HaveEL(EL3) && HaveEL(EL2) && !IsFeatureImplemented(FEAT_SEL2))) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteCNTHP_CVAL_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTHP_CVAL_EL2(X{64}(t));
    end;

###### `MRS <Xt>, CNTP_CVAL_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0010'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectivelyAtEL0InHost() && CNTHCTL_EL2().EL0PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            X{64}(t) = DirectReadCNTHPS_CVAL_EL2();
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            X{64}(t) = DirectReadCNTHP_CVAL_EL2();
        else
            X{64}(t) = DirectReadCNTP_CVAL_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x178);
        else
            X{64}(t) = DirectReadCNTP_CVAL_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            X{64}(t) = DirectReadCNTHPS_CVAL_EL2();
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            X{64}(t) = DirectReadCNTHP_CVAL_EL2();
        else
            X{64}(t) = DirectReadCNTP_CVAL_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTP_CVAL_EL0();
    end;

###### `MSR CNTP_CVAL_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0010'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectivelyAtEL0InHost() && CNTHCTL_EL2().EL0PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHPS_CVAL_EL2(X{64}(t));
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHP_CVAL_EL2(X{64}(t));
        else
            DirectWriteCNTP_CVAL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x178) = X{64}(t);
        else
            DirectWriteCNTP_CVAL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHPS_CVAL_EL2(X{64}(t));
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHP_CVAL_EL2(X{64}(t));
        else
            DirectWriteCNTP_CVAL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTP_CVAL_EL0(X{64}(t));
    end;
