##### ​G8.7.6
CNTHPS_CTL, Counter-timer Secure Physical Timer Control Register
(EL2)

##### G8.7.6 CNTHPS_CTL, Counter-timer Secure Physical Timer Control Register (EL2)

The CNTHPS_CTL characteristics are:

Purpose  
Provides AArch32 access from EL0 to the Secure EL2 physical timer.

<!-- -->

Configuration  
This register is banked between CNTHPS_CTL and CNTHPS_CTL_S and CNTHPS_CTL_NS.

AArch32 System register CNTHPS_CTL bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-6-CNTHPS-CTL-EL2--Counter-timer-Secure-Physical-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthps_ctl_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-6-CNTHPS-CTL-EL2--Counter-timer-Secure-Physical-Timer-Control-Register--EL2-?lang=en#reg_aarch64_cnthps_ctl_el2">CNTHPS_CTL_EL2[31:0]</a>.

This register is present only when FEAT_AA32 is implemented and FEAT_SEL2 is implemented. Otherwise, direct accesses to CNTHPS_CTL are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTHPS_CTL is a 32-bit register.

This register has the following instances:

- CNTHPS_CTL, when EL3 is not implemented or FEAT_AA64 is implemented.
- CNTHPS_CTL_S, when FEAT_AA32EL3 is implemented.
- CNTHPS_CTL_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_cnthps_ctl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a293?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a293" />

</div>

<span id="field_aarch32_cnthps_ctl_fieldset_0_reserved">Bits \[31:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_cnthps_ctl_fieldset_0_istatus">ISTATUS, bit \[2\]</span>  
The status of the timer. This bit indicates whether the timer condition is met:

| **ISTATUS** | **Meaning**                 |
|-------------|-----------------------------|
| `'0'`       | Timer condition is not met. |
| `'1'`       | Timer condition is met.     |

When the value of the CNTHPS_CTL.ENABLE bit is 1, ISTATUS indicates whether the timer condition is met. ISTATUS takes no account of the value of the IMASK bit. If the value of ISTATUS is 1 and the value of IMASK is 0 then the timer interrupt is asserted.

When the value of the CNTHPS_CTL.ENABLE bit is 0, the ISTATUS field is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_cnthps_ctl_fieldset_0_imask">IMASK, bit \[1\]</span>  
Timer interrupt mask bit. Permitted values are:

| **IMASK** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0'`     | Timer interrupt is not masked by the IMASK bit. |
| `'1'`     | Timer interrupt is masked by the IMASK bit.     |

For more information, see the description of the ISTATUS bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_cnthps_ctl_fieldset_0_enable">ENABLE, bit \[0\]</span>  
Enables the timer. Permitted values are:

| **ENABLE** | **Meaning**     |
|------------|-----------------|
| `'0'`      | Timer disabled. |
| `'1'`      | Timer enabled.  |

Setting this bit to 0 disables the timer output signal, but the timer value accessible from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-8-CNTHPS-TVAL--Counter-timer-Secure-Physical-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch32_cnthps_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-8-CNTHPS-TVAL--Counter-timer-Secure-Physical-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch32_cnthps_tval">CNTHPS_TVAL</a> continues to count down.

> #### Note
>
> Disabling the output signal might be a power-saving option.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHPS_CTL

This register is accessed using the encoding for <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-16-CNTP-CTL--Counter-timer-Physical-Timer-Control-register?lang=en#reg_aarch32_cntp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-16-CNTP-CTL--Counter-timer-Physical-Timer-Control-register?lang=en#reg_aarch32_cntp_ctl">CNTP_CTL</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1110'` | `'0010'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x03);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x03);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            R(t) = DirectReadCNTHPS_CTL_EL2()[31:0];
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            R(t) = DirectReadCNTHP_CTL_EL2()[31:0];
        else
            R(t) = DirectReadCNTP_CTL();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadCNTP_CTL_NS();
        else
            R(t) = DirectReadCNTP_CTL();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadCNTP_CTL_NS();
        else
            R(t) = DirectReadCNTP_CTL();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadCNTP_CTL_S();
        else
            R(t) = DirectReadCNTP_CTL_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1110'` | `'0010'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x03);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL0PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x03);
        elsif EffectivelyAtEL0InHost() && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHPS_CTL_EL2{32}(R(t));
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHP_CTL_EL2{32}(R(t));
        else
            DirectWriteCNTP_CTL(R(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && CNTHCTL().PL1PCEN == '0' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteCNTP_CTL_NS(R(t));
        else
            DirectWriteCNTP_CTL(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteCNTP_CTL_NS(R(t));
        else
            DirectWriteCNTP_CTL(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWriteCNTP_CTL_S(R(t));
        else
            DirectWriteCNTP_CTL_NS(R(t));
        end;
    end;
