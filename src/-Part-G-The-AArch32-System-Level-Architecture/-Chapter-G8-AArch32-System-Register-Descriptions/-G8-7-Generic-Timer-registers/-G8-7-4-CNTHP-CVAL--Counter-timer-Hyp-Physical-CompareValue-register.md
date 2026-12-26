##### ​G8.7.4
CNTHP_CVAL, Counter-timer Hyp Physical CompareValue
register

##### G8.7.4 CNTHP_CVAL, Counter-timer Hyp Physical CompareValue register

The CNTHP_CVAL characteristics are:

Purpose  
Holds the compare value for the Hyp mode physical timer.

<!-- -->

Configuration  
This register is banked between CNTHP_CVAL and CNTHP_CVAL_S and CNTHP_CVAL_NS.

AArch32 System register CNTHP_CVAL bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-4-CNTHP-CVAL-EL2--Counter-timer-Physical-Timer-CompareValue-Register--EL2-?lang=en#reg_aarch64_cnthp_cval_el2">CNTHP_CVAL_EL2[63:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to CNTHP_CVAL are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHP_CVAL is a 64-bit register.

This register has the following instances:

- CNTHP_CVAL, when EL3 is not implemented or FEAT_AA64 is implemented.
- CNTHP_CVAL_S, when FEAT_AA32EL3 is implemented.
- CNTHP_CVAL_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_cnthp_cval_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897e1?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897e1" />

</div>

<span id="field_aarch32_cnthp_cval_fieldset_0_comparevalue">CompareValue, bits \[63:0\]</span>  
Holds the EL2 physical timer CompareValue.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl">CNTHP_CTL</a>.ENABLE is 1, the timer condition is met when (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct">CNTPCT</a> - CompareValue) is greater than or equal to zero. This means that CompareValue acts like a 64-bit upcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl">CNTHP_CTL</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl">CNTHP_CTL</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl">CNTHP_CTL</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-19-CNTPCT--Counter-timer-Physical-Count-register?lang=en#reg_aarch32_cntpct">CNTPCT</a> continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are <span class="small">RES0</span>.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHP_CVAL

Accesses to this register use the following encodings in the System register encoding space:

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0110'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        R(t, t2) = DirectReadCNTHP_CVAL();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t, t2) = DirectReadCNTHP_CVAL();
        end;
    end;

###### `MCRR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0110'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        DirectWriteCNTHP_CVAL(R(t, t2));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteCNTHP_CVAL(R(t, t2));
        end;
    end;

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0010'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x04);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x04);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            R(t, t2) = DirectReadCNTHPS_CVAL_EL2();
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            R(t, t2) = DirectReadCNTHP_CVAL_EL2();
        else
            R(t, t2) = DirectReadCNTP_CVAL();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x04);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t, t2) = DirectReadCNTP_CVAL_NS();
        else
            R(t, t2) = DirectReadCNTP_CVAL();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t, t2) = DirectReadCNTP_CVAL_NS();
        else
            R(t, t2) = DirectReadCNTP_CVAL();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t, t2) = DirectReadCNTP_CVAL_S();
        else
            R(t, t2) = DirectReadCNTP_CVAL_NS();
        end;
    end;

###### `MCRR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'1110'` | `'0010'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x04);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x04);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHPS_CVAL_EL2(R(t, t2));
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHP_CVAL_EL2(R(t, t2));
        else
            DirectWriteCNTP_CVAL(R(t, t2));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x04);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteCNTP_CVAL_NS(R(t, t2));
        else
            DirectWriteCNTP_CVAL(R(t, t2));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteCNTP_CVAL_NS(R(t, t2));
        else
            DirectWriteCNTP_CVAL(R(t, t2));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWriteCNTP_CVAL_S(R(t, t2));
        else
            DirectWriteCNTP_CVAL_NS(R(t, t2));
        end;
    end;
