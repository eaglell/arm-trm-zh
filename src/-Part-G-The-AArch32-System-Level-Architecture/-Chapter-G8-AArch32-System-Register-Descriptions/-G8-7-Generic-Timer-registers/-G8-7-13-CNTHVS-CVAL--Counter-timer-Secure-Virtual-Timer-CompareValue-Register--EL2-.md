##### ​G8.7.13
CNTHVS_CVAL, Counter-timer Secure Virtual Timer CompareValue
Register (EL2)

##### G8.7.13 CNTHVS_CVAL, Counter-timer Secure Virtual Timer CompareValue Register (EL2)

The CNTHVS_CVAL characteristics are:

Purpose  
Provides AArch32 access to the compare value for the Secure EL2 virtual timer.

<!-- -->

Configuration  
AArch32 System register CNTHVS_CVAL bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-13-CNTHVS-CVAL-EL2--Counter-timer-Secure-Virtual-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthvs_cval_el2">CNTHVS_CVAL_EL2[63:0]</a>.

This register is present only when FEAT_AA32 is implemented and FEAT_SEL2 is implemented. Otherwise, direct accesses to CNTHVS_CVAL are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTHVS_CVAL is a 64-bit register.

###### Field descriptions

<div id="aarch32_cnthvs_cval_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abba?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abba" />

</div>

<span id="field_aarch32_cnthvs_cval_fieldset_0_comparevalue">CompareValue, bits \[63:0\]</span>  
Holds the EL2 virtual timer CompareValue.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ENABLE is 1, the timer condition is met when (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> - CompareValue) is greater than or equal to zero. This means that CompareValue acts like a 64-bit upcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-12-CNTHVS-CTL--Counter-timer-Secure-Virtual-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthvs_ctl">CNTHVS_CTL</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-24-CNTVCT--Counter-timer-Virtual-Count-register?lang=en#reg_aarch32_cntvct">CNTVCT</a> continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are <span class="small">RES0</span>.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHVS_CVAL

This register is accessed using the encoding for <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-22-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue-register?lang=en#reg_aarch32_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-22-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue-register?lang=en#reg_aarch32_cntv_cval">CNTV_CVAL</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0011'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0VTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x04);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            R(t, t2) = DirectReadCNTHVS_CVAL_EL2();
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            R(t, t2) = DirectReadCNTHV_CVAL_EL2();
        else
            R(t, t2) = DirectReadCNTV_CVAL();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        else
            R(t, t2) = DirectReadCNTV_CVAL();
        end;
    elsif PSTATE.EL == EL2 then
        R(t, t2) = DirectReadCNTV_CVAL();
    elsif PSTATE.EL == EL3 then
        R(t, t2) = DirectReadCNTV_CVAL();
    end;

###### `MCRR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0011'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0VTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x04);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0VTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHVS_CVAL_EL2(R(t, t2));
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHV_CVAL_EL2(R(t, t2));
        else
            DirectWriteCNTV_CVAL(R(t, t2));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_ECV) && CNTHCTL_EL2().EL1TVT == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        else
            DirectWriteCNTV_CVAL(R(t, t2));
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteCNTV_CVAL(R(t, t2));
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTV_CVAL(R(t, t2));
    end;
