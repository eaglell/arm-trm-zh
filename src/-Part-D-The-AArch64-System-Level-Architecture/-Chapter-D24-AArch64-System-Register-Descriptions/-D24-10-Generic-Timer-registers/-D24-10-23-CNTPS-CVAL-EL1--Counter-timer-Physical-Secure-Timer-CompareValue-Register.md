##### ​D24.10.23 CNTPS_CVAL_EL1, Counter-timer
Physical Secure Timer CompareValue Register

##### D24.10.23 CNTPS_CVAL_EL1, Counter-timer Physical Secure Timer CompareValue Register

The CNTPS_CVAL_EL1 characteristics are:

Purpose  
Holds the compare value for the secure physical timer, usually accessible at EL3 but configurably accessible at EL1 in Secure state.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTPS_CVAL_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTPS_CVAL_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cntps_cval_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aae0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aae0" />

</div>

<span id="field_aarch64_cntps_cval_el1_fieldset_0_comparevalue">CompareValue, bits \[63:0\]</span>  
Holds the secure physical timer CompareValue.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ENABLE is 1, and TimerConditionMet is TRUE for the EL1 secure physical timer, the timer condition is met and all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.IMASK is 0, an interrupt is generated.

TimerConditionMet is defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-4-Timers?lang=en#chddaeaj">‘Operation of the CompareValue views of the timers’</a>.

The CompareValue view of the timer acts like a 64-bit upcounter timer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a> continues to count.

If the Generic counter is implemented at a size less than 64 bits, then this field is permitted to be implemented at the same width as the counter, and the upper bits are <span class="small">RES0</span>.

The value of this field is treated as zero-extended in all counter calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTPS_CVAL_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTPS_CVAL_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'111'` | `'1110'` | `'0010'` | `'010'` |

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
                X{64}(t) = DirectReadCNTPS_CVAL_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTPS_CVAL_EL1();
    end;

###### `MSR CNTPS_CVAL_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'111'` | `'1110'` | `'0010'` | `'010'` |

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
                DirectWriteCNTPS_CVAL_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteCNTPS_CVAL_EL1(X{64}(t));
    end;
