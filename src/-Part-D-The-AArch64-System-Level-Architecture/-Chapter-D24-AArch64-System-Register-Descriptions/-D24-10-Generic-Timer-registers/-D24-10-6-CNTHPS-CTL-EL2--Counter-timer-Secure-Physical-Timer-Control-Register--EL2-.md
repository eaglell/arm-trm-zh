##### ​D24.10.6
CNTHPS_CTL_EL2, Counter-timer Secure Physical Timer Control
Register (EL2)

##### D24.10.6 CNTHPS_CTL_EL2, Counter-timer Secure Physical Timer Control Register (EL2)

The CNTHPS_CTL_EL2 characteristics are:

Purpose  
Control register for the Secure EL2 physical timer.

<!-- -->

Configuration  
AArch64 System register CNTHPS_CTL_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-6-CNTHPS-CTL--Counter-timer-Secure-Physical-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthps_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-6-CNTHPS-CTL--Counter-timer-Secure-Physical-Timer-Control-Register--EL2-?lang=en#reg_aarch32_cnthps_ctl">CNTHPS_CTL[31:0]</a>.

This register is present only when FEAT_SEL2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHPS_CTL_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHPS_CTL_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cnthps_ctl_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b189?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b189" />

</div>

<span id="field_aarch64_cnthps_ctl_el2_fieldset_0_reserved">Bits \[63:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cnthps_ctl_el2_fieldset_0_istatus">ISTATUS, bit \[2\]</span>  
The status of the timer. This bit indicates whether the timer condition is met:

| **ISTATUS** | **Meaning**                 |
|-------------|-----------------------------|
| `'0'`       | Timer condition is not met. |
| `'1'`       | Timer condition is met.     |

When the value of the CNTHPS_CTL_EL2.ENABLE bit is 1, ISTATUS indicates whether the timer condition is met. ISTATUS takes no account of the value of the IMASK bit. If the value of ISTATUS is 1 and the value of IMASK is 0 then the timer interrupt is asserted.

When the value of the CNTHPS_CTL_EL2.ENABLE bit is 0, the ISTATUS field is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_cnthps_ctl_el2_fieldset_0_imask">IMASK, bit \[1\]</span>  
Timer interrupt mask bit. Permitted values are:

| **IMASK** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0'`     | Timer interrupt is not masked by the IMASK bit. |
| `'1'`     | Timer interrupt is masked by the IMASK bit.     |

For more information, see the description of the ISTATUS bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cnthps_ctl_el2_fieldset_0_enable">ENABLE, bit \[0\]</span>  
Enables the timer. Permitted values are:

| **ENABLE** | **Meaning**     |
|------------|-----------------|
| `'0'`      | Timer disabled. |
| `'1'`      | Timer enabled.  |

Setting this bit to 0 disables the timer output signal, but the timer value accessible from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-8-CNTHPS-TVAL-EL2--Counter-timer-Secure-Physical-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthps_tval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-8-CNTHPS-TVAL-EL2--Counter-timer-Secure-Physical-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthps_tval_el2">CNTHPS_TVAL_EL2</a> continues to count down.

> #### Note
>
> Disabling the output signal might be a power-saving option.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHPS_CTL_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTHPS_CTL_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0101'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_AA64)) then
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
            X{64}(t) = DirectReadCNTHPS_CTL_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().EEL2 == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadCNTHPS_CTL_EL2();
        end;
    end;

###### `MSR CNTHPS_CTL_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0101'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_SEL2) && IsFeatureImplemented(FEAT_AA64)) then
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
            DirectWriteCNTHPS_CTL_EL2{64}(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR_EL3().EEL2 == '0' then
            Undefined();
        else
            DirectWriteCNTHPS_CTL_EL2{64}(X{64}(t));
        end;
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, CNTP_CTL_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0010'` | `'001'` |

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
            X{64}(t) = DirectReadCNTHPS_CTL_EL2();
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            X{64}(t) = DirectReadCNTHP_CTL_EL2();
        else
            X{64}(t) = DirectReadCNTP_CTL_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x180);
        else
            X{64}(t) = DirectReadCNTP_CTL_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            X{64}(t) = DirectReadCNTHPS_CTL_EL2();
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            X{64}(t) = DirectReadCNTHP_CTL_EL2();
        else
            X{64}(t) = DirectReadCNTP_CTL_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTP_CTL_EL0();
    end;

###### `When FEAT_VHE is implemented MSR CNTP_CTL_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0010'` | `'001'` |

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
            DirectWriteCNTHPS_CTL_EL2{64}(X{64}(t));
        elsif EffectivelyAtEL0InHost() && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHP_CTL_EL2{64}(X{64}(t));
        else
            DirectWriteCNTP_CTL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().EL1PCEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CNTHCTL_EL2().EL1PTEN == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x180) = X{64}(t);
        else
            DirectWriteCNTP_CTL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) && IsCurrentSecurityState(SS_Secure) && IsFeatureImplemented(FEAT_SEL2) then
            DirectWriteCNTHPS_CTL_EL2{64}(X{64}(t));
        elsif ELIsInHost(EL2) && !IsCurrentSecurityState(SS_Secure) then
            DirectWriteCNTHP_CTL_EL2{64}(X{64}(t));
        else
            DirectWriteCNTP_CTL_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTP_CTL_EL0(X{64}(t));
    end;
