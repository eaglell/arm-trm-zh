##### ​D24.10.24 CNTPS_TVAL_EL1, Counter-timer
Physical Secure Timer TimerValue Register

##### D24.10.24 CNTPS_TVAL_EL1, Counter-timer Physical Secure Timer TimerValue Register

The CNTPS_TVAL_EL1 characteristics are:

Purpose  
Holds the timer value for the secure physical timer, usually accessible at EL3 but configurably accessible at EL1 in Secure state.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTPS_TVAL_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTPS_TVAL_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cntps_tval_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a76c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a76c" />

</div>

<span id="field_aarch64_cntps_tval_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cntps_tval_el1_fieldset_0_timervalue">TimerValue, bits \[31:0\]</span>  
The TimerValue view of the secure physical timer.

On a read of this register:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ENABLE is 0, the value returned is <span class="small">UNKNOWN</span>.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ENABLE is 1, the value returned is (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-23-CNTPS-CVAL-EL1--Counter-timer-Physical-Secure-Timer-CompareValue-Register?lang=en#reg_aarch64_cntps_cval_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-23-CNTPS-CVAL-EL1--Counter-timer-Physical-Secure-Timer-CompareValue-Register?lang=en#reg_aarch64_cntps_cval_el1">CNTPS_CVAL_EL1</a> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a>).

On a write of this register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-23-CNTPS-CVAL-EL1--Counter-timer-Physical-Secure-Timer-CompareValue-Register?lang=en#reg_aarch64_cntps_cval_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-23-CNTPS-CVAL-EL1--Counter-timer-Physical-Secure-Timer-CompareValue-Register?lang=en#reg_aarch64_cntps_cval_el1">CNTPS_CVAL_EL1</a> is set to (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a> + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ENABLE is 1, the timer condition is met when (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-23-CNTPS-CVAL-EL1--Counter-timer-Physical-Secure-Timer-CompareValue-Register?lang=en#reg_aarch64_cntps_cval_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-23-CNTPS-CVAL-EL1--Counter-timer-Physical-Secure-Timer-CompareValue-Register?lang=en#reg_aarch64_cntps_cval_el1">CNTPS_CVAL_EL1</a>) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-22-CNTPS-CTL-EL1--Counter-timer-Physical-Secure-Timer-Control-Register?lang=en#reg_aarch64_cntps_ctl_el1">CNTPS_CTL_EL1</a>.ENABLE is 0, the TimerValue cannot be read but continues to decrement. When the timer is enabled, the TimerValue represents the elapsed time whether that time was spent enabled or disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTPS_TVAL_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTPS_TVAL_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'111'` | `'1110'` | `'0010'` | `'000'` |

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
                if CNTPS_CTL_EL1().ENABLE == '0' then
                    X{64}(t) = ARBITRARY:bits(64);
                else
                    X{64}(t) = ZeroExtend{64}((CNTPS_CVAL_EL1() - PhysicalCountInt())[31:0]);
                end;
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CNTPS_CTL_EL1().ENABLE == '0' then
            X{64}(t) = ARBITRARY:bits(64);
        else
            X{64}(t) = ZeroExtend{64}((CNTPS_CVAL_EL1() - PhysicalCountInt())[31:0]);
        end;
    end;

###### `MSR CNTPS_TVAL_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'111'` | `'1110'` | `'0010'` | `'000'` |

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
                CNTPS_CVAL_EL1() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        CNTPS_CVAL_EL1() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
    end;
