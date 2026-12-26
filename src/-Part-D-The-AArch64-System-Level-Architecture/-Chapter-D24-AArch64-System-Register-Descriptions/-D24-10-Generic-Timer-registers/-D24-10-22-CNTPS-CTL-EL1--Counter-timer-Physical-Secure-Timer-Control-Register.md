##### ​D24.10.22
CNTPS_CTL_EL1, Counter-timer Physical Secure Timer Control
Register

##### D24.10.22 CNTPS_CTL_EL1, Counter-timer Physical Secure Timer Control Register

The CNTPS_CTL_EL1 characteristics are:

Purpose  
Control register for the secure physical timer, usually accessible at EL3 but configurably accessible at EL1 in Secure state.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTPS_CTL_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTPS_CTL_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cntps_ctl_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af58?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af58" />

</div>

<span id="field_aarch64_cntps_ctl_el1_fieldset_0_reserved">Bits \[63:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cntps_ctl_el1_fieldset_0_istatus">ISTATUS, bit \[2\]</span>  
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

<span id="field_aarch64_cntps_ctl_el1_fieldset_0_imask">IMASK, bit \[1\]</span>  
Timer interrupt mask bit. Permitted values are:

| **IMASK** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0'`     | Timer interrupt is not masked by the IMASK bit. |
| `'1'`     | Timer interrupt is masked by the IMASK bit.     |

For more information, see the description of the ISTATUS bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_cntps_ctl_el1_fieldset_0_enable">ENABLE, bit \[0\]</span>  
Enables the timer. Permitted values are:

| **ENABLE** | **Meaning**     |
|------------|-----------------|
| `'0'`      | Timer disabled. |
| `'1'`      | Timer enabled.  |

Setting this bit to 0 disables the timer output signal, but the timer value accessible from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-24-CNTPS-TVAL-EL1--Counter-timer-Physical-Secure-Timer-TimerValue-Register?lang=en#reg_aarch64_cntps_tval_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-24-CNTPS-TVAL-EL1--Counter-timer-Physical-Secure-Timer-TimerValue-Register?lang=en#reg_aarch64_cntps_tval_el1">CNTPS_TVAL_EL1</a> continues to count down.

> #### Note
>
> Disabling the output signal might be a power-saving option.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTPS_CTL_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTPS_CTL_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'111'` | `'1110'` | `'0010'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && SCR_EL3().NS == '0' then
            if HaveEL(EL3) && EL3SDDUndefPriority() && SCR_EL3().ST == '0' then
                Undefined();
            elsif SCR_EL3().EEL2 == '1' then
                Undefined();
            elsif SCR_EL3().ST == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                X{64}(t) = DirectReadCNTPS_CTL_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTPS_CTL_EL1();
    end;

###### `MSR CNTPS_CTL_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'111'` | `'1110'` | `'0010'` | `'001'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && SCR_EL3().NS == '0' then
            if HaveEL(EL3) && EL3SDDUndefPriority() && SCR_EL3().ST == '0' then
                Undefined();
            elsif SCR_EL3().EEL2 == '1' then
                Undefined();
            elsif SCR_EL3().ST == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                DirectWriteCNTPS_CTL_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTPS_CTL_EL1(X{64}(t));
    end;
