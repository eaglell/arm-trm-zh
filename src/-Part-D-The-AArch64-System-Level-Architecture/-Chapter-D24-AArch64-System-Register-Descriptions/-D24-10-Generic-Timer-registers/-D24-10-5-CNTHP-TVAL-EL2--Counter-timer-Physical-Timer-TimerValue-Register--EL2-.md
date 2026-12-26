##### ​D24.10.5
CNTHP_TVAL_EL2, Counter-timer Physical Timer TimerValue Register
(EL2)

##### D24.10.5 CNTHP_TVAL_EL2, Counter-timer Physical Timer TimerValue Register (EL2)

The CNTHP_TVAL_EL2 characteristics are:

Purpose  
Holds the timer value for the EL2 physical timer.

<!-- -->

Configuration  
AArch64 System register CNTHP_TVAL_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-5-CNTHP-TVAL--Counter-timer-Hyp-Physical-Timer-TimerValue-register?lang=en#reg_aarch32_cnthp_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-5-CNTHP-TVAL--Counter-timer-Hyp-Physical-Timer-TimerValue-register?lang=en#reg_aarch32_cnthp_tval">CNTHP_TVAL[31:0]</a>.

This register is present only when (EL3 is implemented or (EL3 is not implemented, EL2 is implemented, and FEAT_SEL2 is not implemented)) and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHP_TVAL_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHP_TVAL_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cnthp_tval_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89adb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89adb" />

</div>

<span id="field_aarch64_cnthp_tval_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cnthp_tval_el2_fieldset_0_timervalue">TimerValue, bits \[31:0\]</span>  
The TimerValue view of the EL2 physical timer.

On a read of this register:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ENABLE is 0, the value returned is <span class="small">UNKNOWN</span>.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ENABLE is 1, the value returned is (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2">CNTHP_CVAL_EL2</a> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a>).

On a write of this register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2">CNTHP_CVAL_EL2</a> is set to (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a> + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ENABLE is 1, the timer condition is met when (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2">CNTHP_CVAL_EL2</a>) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-3-CNTHP-CTL-EL2--Counter-timer-Hypervisor-Physical-Timer-Control-Register?lang=en#reg_aarch64_cnthp_ctl_el2">CNTHP_CTL_EL2</a>.ENABLE is 0, the TimerValue cannot be read but continues to decrement. When the timer is enabled, the TimerValue represents the elapsed time whether that time was spent enabled or disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHP_TVAL_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `CNTHP_TVAL_EL2` or `CNTP_TVAL_EL0` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTHP_TVAL_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0010'` | `'000'` |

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
        if CNTHP_CTL_EL2().ENABLE == '0' then
            X{64}(t) = ARBITRARY:bits(64);
        else
            X{64}(t) = ZeroExtend{64}((CNTHP_CVAL_EL2() - PhysicalCountInt())[31:0]);
        end;
    elsif PSTATE.EL == EL3 then
        if CNTHP_CTL_EL2().ENABLE == '0' then
            X{64}(t) = ARBITRARY:bits(64);
        else
            X{64}(t) = ZeroExtend{64}((CNTHP_CVAL_EL2() - PhysicalCountInt())[31:0]);
        end;
    end;

###### `MSR CNTHP_TVAL_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0010'` | `'000'` |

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
        CNTHP_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
    elsif PSTATE.EL == EL3 then
        CNTHP_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
    end;

###### `MRS <Xt>, CNTP_TVAL_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0010'` | `'000'` |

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
            if CNTHPS_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHPS_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            if CNTHP_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHP_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' && EffectivelyAtEL0NotInHost() then
            if CNTP_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTP_CVAL_EL0() - (PhysicalCountInt() - CNTPOFF_EL2()))[31:0]);
            end;
        else
            if CNTP_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTP_CVAL_EL0() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' then
            if CNTP_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTP_CVAL_EL0() - (PhysicalCountInt() - CNTPOFF_EL2()))[31:0]);
            end;
        else
            if CNTP_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTP_CVAL_EL0() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            if CNTHPS_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHPS_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            if CNTHP_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHP_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        else
            if CNTP_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTP_CVAL_EL0() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if CNTP_CTL_EL0().ENABLE == '0' then
            X{64}(t) = ARBITRARY:bits(64);
        else
            X{64}(t) = ZeroExtend{64}((CNTP_CVAL_EL0() - PhysicalCountInt())[31:0]);
        end;
    end;

###### `MSR CNTP_TVAL_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0010'` | `'000'` |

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
            CNTHPS_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            CNTHP_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' && EffectivelyAtEL0NotInHost() then
            CNTP_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTPOFF_EL2();
        else
            CNTP_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' then
            CNTP_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTPOFF_EL2();
        else
            CNTP_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            CNTHPS_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            CNTHP_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        else
            CNTP_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL3 then
        CNTP_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
    end;
