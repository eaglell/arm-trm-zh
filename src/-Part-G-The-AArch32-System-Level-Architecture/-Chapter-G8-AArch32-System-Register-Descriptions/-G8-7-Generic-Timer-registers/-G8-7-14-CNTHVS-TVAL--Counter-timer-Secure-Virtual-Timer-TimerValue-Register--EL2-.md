##### ​G8.7.14
CNTHVS_TVAL, Counter-timer Secure Virtual Timer TimerValue
Register (EL2)

##### G8.7.14 CNTHVS_TVAL, Counter-timer Secure Virtual Timer TimerValue Register (EL2)

The CNTHVS_TVAL characteristics are:

Purpose  
Provides AArch32 access to the timer value for the Secure EL2 virtual timer.

<!-- -->

Configuration  
AArch32 System register CNTHVS_TVAL bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-14-CNTHVS-TVAL-EL2--Counter-timer-Secure-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_tval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-14-CNTHVS-TVAL-EL2--Counter-timer-Secure-Virtual-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_tval_el2">CNTHVS_TVAL_EL2[31:0]</a>.

This register is present only when FEAT_AA32 is implemented and FEAT_SEL2 is implemented. Otherwise, direct accesses to CNTHVS_TVAL are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTHVS_TVAL is a 32-bit register.

###### Field descriptions

<div id="aarch32_cnthvs_tval_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898ba?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898ba" />

</div>

<span id="field_aarch32_cnthvs_tval_fieldset_0_timervalue">TimerValue, bits \[31:0\]</span>  
The TimerValue view of the EL2 virtual timer.

On a read of this register:

- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ENABLE is 0, the value returned is <span class="small">UNKNOWN</span>.
- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ENABLE is 1, the value returned is (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval">CNTHVS_CVAL</a> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a>).

On a write of this register, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval">CNTHVS_CVAL</a> is set to (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ENABLE is 1, the timer condition is met when (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-13-CNTHVS-CVAL--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch32_cnthvs_cval">CNTHVS_CVAL</a>) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ENABLE is 0, the TimerValue cannot be read but continues to decrement. When the timer is enabled, the TimerValue represents the elapsed time whether that time was spent enabled or disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHVS_TVAL

This register is accessed using the encoding for <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-23-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue-register?lang=en#reg_aarch32_cntv_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-23-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue-register?lang=en#reg_aarch32_cntv_tval">CNTV_TVAL</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1110'` | `'0011'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0VTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x03);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            if CNTHVS_CTL_EL2().ENABLE == '0' then
                R(t) = ARBITRARY:bits(32);
            else
                R(t) = (CNTHVS_CVAL_EL2() - PhysicalCountInt())[31:0];
            end;
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            if CNTHV_CTL_EL2().ENABLE == '0' then
                R(t) = ARBITRARY:bits(32);
            else
                R(t) = (CNTHV_CVAL_EL2() - PhysicalCountInt())[31:0];
            end;
        else
            if CNTV_CTL().ENABLE == '0' then
                R(t) = ARBITRARY:bits(32);
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
                R(t) = (CNTV_CVAL() - (PhysicalCountInt() - CNTVOFF_EL2()))[31:0];
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
                R(t) = (CNTV_CVAL() - (PhysicalCountInt() - CNTVOFF()))[31:0];
            else
                R(t) = (CNTV_CVAL() - PhysicalCountInt())[31:0];
            end;
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        else
            if CNTV_CTL().ENABLE == '0' then
                R(t) = ARBITRARY:bits(32);
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
                R(t) = (CNTV_CVAL() - (PhysicalCountInt() - CNTVOFF_EL2()))[31:0];
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
                R(t) = (CNTV_CVAL() - (PhysicalCountInt() - CNTVOFF()))[31:0];
            else
                R(t) = (CNTV_CVAL() - PhysicalCountInt())[31:0];
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if CNTV_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        else
            R(t) = (CNTV_CVAL() - (PhysicalCountInt() - CNTVOFF()))[31:0];
        end;
    elsif PSTATE.EL == EL3 then
        if CNTV_CTL().ENABLE == '0' then
            R(t) = ARBITRARY:bits(32);
        elsif HaveEL(EL2) then
            R(t) = (CNTV_CVAL() - (PhysicalCountInt() - CNTVOFF()))[31:0];
        else
            R(t) = (CNTV_CVAL() - PhysicalCountInt())[31:0];
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1110'` | `'0011'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0VTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x03);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            CNTHVS_CVAL_EL2() = SignExtend{64}(R(t)) + PhysicalCountInt();
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            CNTHV_CVAL_EL2() = SignExtend{64}(R(t)) + PhysicalCountInt();
        else
            if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
                CNTV_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTVOFF_EL2();
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
                CNTV_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTVOFF();
            else
                CNTV_CVAL() = SignExtend{64}(R(t)) + PhysicalCountInt();
            end;
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        else
            if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
                CNTV_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTVOFF_EL2();
            elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
                CNTV_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTVOFF();
            else
                CNTV_CVAL() = SignExtend{64}(R(t)) + PhysicalCountInt();
            end;
        end;
    elsif PSTATE.EL == EL2 then
        CNTV_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTVOFF();
    elsif PSTATE.EL == EL3 then
        if HaveEL(EL2) then
            CNTV_CVAL() = (SignExtend{64}(R(t)) + PhysicalCountInt()) - CNTVOFF();
        else
            CNTV_CVAL() = SignExtend{64}(R(t)) + PhysicalCountInt();
        end;
    end;
