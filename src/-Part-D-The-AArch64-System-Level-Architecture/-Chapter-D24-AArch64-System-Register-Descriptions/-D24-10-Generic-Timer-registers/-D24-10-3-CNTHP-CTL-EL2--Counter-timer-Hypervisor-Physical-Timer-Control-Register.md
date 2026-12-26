##### ​D24.10.3
CNTHP_CTL_EL2, Counter-timer Hypervisor Physical Timer Control
Register

##### D24.10.3 CNTHP_CTL_EL2, Counter-timer Hypervisor Physical Timer Control Register

The CNTHP_CTL_EL2 characteristics are:

Purpose  
Control register for the EL2 physical timer.

<!-- -->

Configuration  
AArch64 System register CNTHP_CTL_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-3-CNTHP-CTL--Counter-timer-Hyp-Physical-Timer-Control-register?lang=en#reg_aarch32_cnthp_ctl">CNTHP_CTL[31:0]</a>.

This register is present only when (EL3 is implemented or (EL3 is not implemented, EL2 is implemented, and FEAT_SEL2 is not implemented)) and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTHP_CTL_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
CNTHP_CTL_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cnthp_ctl_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a575?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a575" />

</div>

<span id="field_aarch64_cnthp_ctl_el2_fieldset_0_reserved">Bits \[63:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cnthp_ctl_el2_fieldset_0_istatus">ISTATUS, bit \[2\]</span>  
The status of the timer. This bit indicates whether the timer condition is met:

| **ISTATUS** | **Meaning**                 |
|-------------|-----------------------------|
| `'0'`       | Timer condition is not met. |
| `'1'`       | Timer condition is met.     |

When the value of the ENABLE bit is 1, ISTATUS indicates whether the timer condition is met. ISTATUS takes no account of the value of the IMASK bit. If the value of ISTATUS is 1 and the value of IMASK is 0 then the timer interrupt is asserted.

When the value of the ENABLE bit is 0, the ISTATUS field is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_cnthp_ctl_el2_fieldset_0_imask">IMASK, bit \[1\]</span>  
Timer interrupt mask bit. Permitted values are:

| **IMASK** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0'`     | Timer interrupt is not masked by the IMASK bit. |
| `'1'`     | Timer interrupt is masked by the IMASK bit.     |

For more information, see the description of the ISTATUS bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cnthp_ctl_el2_fieldset_0_enable">ENABLE, bit \[0\]</span>  
Enables the timer. Permitted values are:

| **ENABLE** | **Meaning**     |
|------------|-----------------|
| `'0'`      | Timer disabled. |
| `'1'`      | Timer enabled.  |

Setting this bit to 0 disables the timer output signal, but the timer value accessible from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-5-CNTHP-TVAL-EL2--Counter-timer-Physical-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthp_tval_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-5-CNTHP-TVAL-EL2--Counter-timer-Physical-Timer-TimerValue-Register--EL2-?lang=en#reg_aarch64_cnthp_tval_el2">CNTHP_TVAL_EL2</a> continues to count down.

> #### Note
>
> Disabling the output signal might be a power-saving option.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTHP_CTL_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `CNTHP_CTL_EL2` or `CNTP_CTL_EL0` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTHP_CTL_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0010'` | `'001'` |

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
        X{64}(t) = DirectReadCNTHP_CTL_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTHP_CTL_EL2();
    end;

###### `MSR CNTHP_CTL_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1110'` | `'0010'` | `'001'` |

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
        DirectWriteCNTHP_CTL_EL2{64}(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTHP_CTL_EL2{64}(X{64}(t));
    end;

###### `MRS <Xt>, CNTP_CTL_EL0`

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

###### `MSR CNTP_CTL_EL0, <Xt>`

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
