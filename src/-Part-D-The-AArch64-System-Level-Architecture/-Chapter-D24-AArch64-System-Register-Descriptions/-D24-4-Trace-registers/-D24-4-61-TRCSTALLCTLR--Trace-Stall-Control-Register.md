##### ​D24.4.61
TRCSTALLCTLR, Trace Stall Control Register

##### D24.4.61 TRCSTALLCTLR, Trace Stall Control Register

The TRCSTALLCTLR characteristics are:

Purpose  
Enables trace unit functionality that prevents trace unit buffer overflows.

<!-- -->

Configuration  
AArch64 System register TRCSTALLCTLR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-70-TRCSTALLCTLR--Trace-Stall-Control-Register?lang=en#reg_ext_trcstallctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-70-TRCSTALLCTLR--Trace-Stall-Control-Register?lang=en#reg_ext_trcstallctlr">TRCSTALLCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, and TRCIDR3.STALLCTL == `'1'`. Otherwise, direct accesses to TRCSTALLCTLR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCSTALLCTLR is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcstallctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a31b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a31b" />

</div>

<span id="field_aarch64_trcstallctlr_fieldset_0_reserved">Bits \[63:14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcstallctlr_fieldset_0_nooverflow">NOOVERFLOW, bit \[13\]</span>  
<span id="field_aarch64_trcstallctlr_fieldset_0_nooverflow_nooverflow">When TRCIDR3.NOOVERFLOW == `'1'`:</span>  
Trace overflow prevention.

| **NOOVERFLOW** | **Meaning**                                        |
|----------------|----------------------------------------------------|
| `'0'`          | Trace unit buffer overflow prevention is disabled. |
| `'1'`          | Trace unit buffer overflow prevention is enabled.  |

> #### Note
>
> Enabling this feature might cause a significant performance impact.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcstallctlr_fieldset_0_nooverflow_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_TRCSTALLCTLR_fieldset_0_Reserved">Bits \[12:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcstallctlr_fieldset_0_istall">ISTALL, bit \[8\]</span>  
Instruction stall control. Controls if a trace unit can stall the PE when the trace buffer space is less than LEVEL.

| **ISTALL** | **Meaning**                           |
|------------|---------------------------------------|
| `'0'`      | The trace unit must not stall the PE. |
| `'1'`      | The trace unit can stall the PE.      |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[7:4\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcstallctlr_fieldset_0_level">LEVEL, bits \[3:0\]</span>  
Threshold level field. The field can support 16 monotonic levels from `'0000'` to `'1111'`.

The value `'0000'` defines the Minimal invasion level. This setting has a greater risk of a trace unit buffer overflow.

The value `'1111'` defines the Maximum invasion level. This setting has a reduced risk of a trace unit buffer overflow.

> #### Note
>
> For some implementations, invasion might occur at the minimal invasion level.

One or more of the least significant bits of LEVEL are permitted to be <span class="small">RES0</span>. Arm recommends that LEVEL\[3:2\] are fully implemented. Arm strongly recommends that LEVEL\[3\] is always implemented. If one or more bits are <span class="small">RES0</span> and are written with a nonzero value, the effective value of LEVEL is rounded down to the nearest power of 2 value which has the <span class="small">RES0</span> bits as zero. For example, if LEVEL\[1:0\] are <span class="small">RES0</span> and a value of `'1110'` is written to LEVEL, the effective value of LEVEL is `'1100'`.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TRCSTALLCTLR

Must be programmed if implemented.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCSTALLCTLR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'1011'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && TRCIDR3().STALLCTL == '1') then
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
            X{64}(t) = DirectReadTRCSTALLCTLR();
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
            X{64}(t) = DirectReadTRCSTALLCTLR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCSTALLCTLR();
        end;
    end;

###### `MSR TRCSTALLCTLR, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'1011'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && TRCIDR3().STALLCTL == '1') then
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
            DirectWriteTRCSTALLCTLR(X{64}(t));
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
            DirectWriteTRCSTALLCTLR(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCSTALLCTLR(X{64}(t));
        end;
    end;
