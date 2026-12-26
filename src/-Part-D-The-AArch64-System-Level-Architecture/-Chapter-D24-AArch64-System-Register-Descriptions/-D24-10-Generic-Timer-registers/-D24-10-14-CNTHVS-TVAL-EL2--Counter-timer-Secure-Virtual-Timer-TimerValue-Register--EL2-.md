##### ​D24.10.14 CNTHVS_TVAL_EL2, Counter-timer
Secure Virtual Timer TimerValue Register (EL2)

##### D24.10.14 CNTHVS_TVAL_EL2, Counter-timer Secure Virtual Timer TimerValue Register (EL2)

The CNTHVS_TVAL_EL2 characteristics are:

Purpose  
Holds the timer value for the Secure EL2 virtual timer.

<!-- -->

Configuration  
AArch64 System register CNTHVS_TVAL_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-14-CNTHVS-TVAL--Counter-timer-Secure-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-14-CNTHVS-TVAL--Counter-timer-Secure-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_tval">CNTHVS_TVAL[31:0]</a>.

This register is present only when FEAT_SEL2 is implemented, FEAT_VHE is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHVS_TVAL_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHVS_TVAL_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cnthvs_tval_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d2a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d2a" />

</div>

<span id="field_aarch64_cnthvs_tval_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cnthvs_tval_el2_fieldset_0_timervalue">TimerValue, bits \[31:0\]</span>  
The TimerValue view of the EL2 virtual timer.

On a read of this register:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ENABLE is 0, the value returned is <span class="small">UNKNOWN</span>.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ENABLE is 1, the value returned is (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2">CNTHVS_CVAL_EL2</a> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>).

On a write of this register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2">CNTHVS_CVAL_EL2</a> is set to (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a> + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ENABLE is 1, the timer condition is met when ((<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2">CNTHVS_CVAL_EL2</a>) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-12-CNTHVS-CTL-EL2--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthvs_ctl_el2">CNTHVS_CTL_EL2</a>.ENABLE is 0, the TimerValue cannot be read but continues to decrement. When the timer is enabled, the TimerValue represents the elapsed time whether that time was spent enabled or disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHVS_TVAL_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTHVS_TVAL_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0100'` | `'000'` |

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
            if CNTHVS_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHVS_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().EEL2 == '0' then
            Undefined();
        else
            if CNTHVS_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHVS_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        end;
    end;

###### `MSR CNTHVS_TVAL_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0100'` | `'000'` |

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
            CNTHVS_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().EEL2 == '0' then
            Undefined();
        else
            CNTHVS_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    end;

###### `MRS <Xt>, CNTV_TVAL_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL2) then
            if CNTV_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - (PhysicalCountInt() - CNTVOFF_EL2()))[31:0]);
            end;
        else
            if CNTV_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif EffectivelyAtEL0InHost() then
        if CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif IsCurrentSecurityState(SS_Secure) then
            if CNTHVS_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHVS_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        else
            if CNTHV_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHV_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL2) then
            if CNTV_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - (PhysicalCountInt() - CNTVOFF_EL2()))[31:0]);
            end;
        else
            if CNTV_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            if CNTHVS_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHVS_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            if CNTHV_CTL_EL2().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTHV_CVAL_EL2() - PhysicalCountInt())[31:0]);
            end;
        elsif !ELIsInHost(EL2) then
            if CNTV_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - (PhysicalCountInt() - CNTVOFF_EL2()))[31:0]);
            end;
        else
            if CNTV_CTL_EL0().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - PhysicalCountInt())[31:0]);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if CNTV_CTL_EL0().ENABLE == '0' then
            X{64}(t) = ARBITRARY:bits(64);
        elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
            X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - (PhysicalCountInt() - CNTVOFF_EL2()))[31:0]);
        elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
            X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - (PhysicalCountInt() - CNTVOFF()))[31:0]);
        else
            X{64}(t) = ZeroExtend{64}((CNTV_CVAL_EL0() - PhysicalCountInt())[31:0]);
        end;
    end;

###### `MSR CNTV_TVAL_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL2) then
            CNTV_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTVOFF_EL2();
        else
            CNTV_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif EffectivelyAtEL0InHost() then
        if CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif IsCurrentSecurityState(SS_Secure) then
            CNTHVS_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        else
            CNTHV_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL2) then
            CNTV_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTVOFF_EL2();
        else
            CNTV_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            CNTHVS_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            CNTHV_CVAL_EL2() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        elsif !ELIsInHost(EL2) then
            CNTV_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTVOFF_EL2();
        else
            CNTV_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    elsif PSTATE.EL == EL3 then
        if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
            CNTV_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTVOFF_EL2();
        elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
            CNTV_CVAL_EL0() = (SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt()) - CNTVOFF();
        else
            CNTV_CVAL_EL0() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    end;
