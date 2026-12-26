##### ​D24.4.49
TRCITEEDCR, Instrumentation Trace Extension External Debug
Control Register

##### D24.4.49 TRCITEEDCR, Instrumentation Trace Extension External Debug Control Register

The TRCITEEDCR characteristics are:

Purpose  
Controls instrumentation trace filtering.

<!-- -->

Configuration  
AArch64 System register TRCITEEDCR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-46-TRCITEEDCR--Instrumentation-Trace-Extension-External-Debug-Control-Register?lang=en#reg_ext_trciteedcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-46-TRCITEEDCR--Instrumentation-Trace-Extension-External-Debug-Control-Register?lang=en#reg_ext_trciteedcr">TRCITEEDCR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, and FEAT_ITE is implemented. Otherwise, direct accesses to TRCITEEDCR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCITEEDCR is a 64-bit register.

###### Field descriptions

<div id="aarch64_trciteedcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae5b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae5b" />

</div>

<span id="field_aarch64_trciteedcr_fieldset_0_reserved">Bits \[63:7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trciteedcr_fieldset_0_rl">RL, bit \[6\]</span>  
<span id="field_aarch64_trciteedcr_fieldset_0_rl_rl">When FEAT_RME is implemented:</span>  
Instrumentation Trace in Realm state.

| **RL** | **Meaning**                                      |
|--------|--------------------------------------------------|
| `'0'`  | Instrumentation trace prohibited in Realm state. |
| `'1'`  | Instrumentation trace permitted in Realm state.  |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

This field is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO and TRCITEEDCR.E\<m\> to control whether Instrumentation trace is permitted or prohibited in Realm state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trciteedcr_fieldset_0_rl_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trciteedcr_fieldset_0_s">S, bit \[5\]</span>  
<span id="field_aarch64_trciteedcr_fieldset_0_s_s">When HaveSecureState():</span>  
Instrumentation Trace in Secure state.

| **S** | **Meaning**                                       |
|-------|---------------------------------------------------|
| `'0'` | Instrumentation trace prohibited in Secure state. |
| `'1'` | Instrumentation trace permitted in Secure state.  |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

When FEAT_RME is not implemented, this field is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO, TRCITEEDCR.E3, and TRCITEEDCR.E\<m\> to control whether Instrumentation trace is permitted or prohibited in Secure state.

When FEAT_RME is implemented, this field is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO and TRCITEEDCR.E\<m\> to control whether Instrumentation trace is permitted or prohibited in Secure state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trciteedcr_fieldset_0_s_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trciteedcr_fieldset_0_ns">NS, bit \[4\]</span>  
<span id="field_aarch64_trciteedcr_fieldset_0_ns_ns">When EL3 is implemented or NonSecureOnlyImplementation():</span>  
Instrumentation Trace in Non-secure state.

| **NS** | **Meaning**                                           |
|--------|-------------------------------------------------------|
| `'0'`  | Instrumentation trace prohibited in Non-secure state. |
| `'1'`  | Instrumentation trace permitted in Non-secure state.  |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

This field is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO and TRCITEEDCR.E\<m\> to control whether Instrumentation trace is permitted or prohibited in Non-secure state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trciteedcr_fieldset_0_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trciteedcr_fieldset_0_e3">E3, bit \[3\]</span>  
<span id="field_aarch64_trciteedcr_fieldset_0_e3_e3">When EL3 is implemented:</span>  
Instrumentation Trace Enable at EL3.

| **E3** | **Meaning**                              |
|--------|------------------------------------------|
| `'0'`  | Instrumentation trace prohibited at EL3. |
| `'1'`  | Instrumentation trace permitted at EL3.  |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

When FEAT_RME is not implemented, TRCITEEDCR.E3 is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO and TRCITEEDCR.S to control whether Instrumentation trace is permitted or prohibited at EL3.

When FEAT_RME is implemented, TRCITEEDCR.E3 is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO to control whether Instrumentation trace is permitted or prohibited at EL3.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trciteedcr_fieldset_0_e3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trciteedcr_fieldset_0_em">E\<m\>, bit \[m\], for m = 2 to 0</span>  
Instrumentation Trace Enable at EL\<m\>.

| **E\<m\>** | **Meaning**                                  |
|------------|----------------------------------------------|
| `'0'`      | Instrumentation trace prohibited at EL\<m\>. |
| `'1'`      | Instrumentation trace permitted at EL\<m\>.  |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

This bit is used in conjunction with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-25-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_aarch64_trcconfigr">TRCCONFIGR</a>.ITO, TRCITEEDCR.NS, TRCITEEDCR.S, and TRCITEEDCR.RL to control whether Instrumentation trace is permitted or prohibited at EL\<m\> in the specified Security states.

TRCITEEDCR.E\<2\> is <span class="small">RES0</span> if EL2 is not implemented in any Security states.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCITEEDCR

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCITEEDCR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0010'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && IsFeatureImplemented(FEAT_ITE)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRC == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCITEEDCR();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCITEEDCR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCITEEDCR();
        end;
    end;

###### `MSR TRCITEEDCR, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0010'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && IsFeatureImplemented(FEAT_ITE)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRC == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCITEEDCR(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCITEEDCR(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCITEEDCR(X{64}(t));
        end;
    end;
