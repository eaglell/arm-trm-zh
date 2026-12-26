##### ​D24.4.50
TRCOSLSR, Trace OS Lock Status Register

##### D24.4.50 TRCOSLSR, Trace OS Lock Status Register

The TRCOSLSR characteristics are:

Purpose  
Returns the status of the Trace OS Lock.

<!-- -->

Configuration  
AArch64 System register TRCOSLSR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-49-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_ext_trcoslsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-49-TRCOSLSR--Trace-OS-Lock-Status-Register?lang=en#reg_ext_trcoslsr">TRCOSLSR[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCOSLSR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCOSLSR is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcoslsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2b8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2b8" />

</div>

<span id="field_aarch64_trcoslsr_fieldset_0_reserved">Bits \[63:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcoslsr_fieldset_0_oslm">OSLM, bits \[4:3, 0\]</span>  
The OSLM field is split as follows:

- OSLM\[2:1\] is bits\[4:3\].
- OSLM\[0\] is bit\[0\].

OS Lock model.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OSLM** | **Meaning**                                                                           |
|----------|---------------------------------------------------------------------------------------|
| `'000'`  | Trace OS Lock is not implemented.                                                     |
| `'010'`  | Trace OS Lock is implemented.                                                         |
| `'100'`  | Trace OS Lock is not implemented, and the trace unit is controlled by the PE OS Lock. |

All other values are reserved.

When FEAT_ETE is implemented, the values `'000'` and `'010'` are not permitted.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_TRCOSLSR_fieldset_0_Reserved">Bit \[2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcoslsr_fieldset_0_oslk">OSLK, bit \[1\]</span>  
OS Lock status.

| **OSLK** | **Meaning**              |
|----------|--------------------------|
| `'0'`    | The OS Lock is unlocked. |
| `'1'`    | The OS Lock is locked.   |

When FEAT_ETE is implemented, this field indicates the state of the PE OS Lock.

When FEAT_ETMv4 is implemented, this field indicates the state of the Trace OS Lock.

###### Accessing TRCOSLSR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCOSLSR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0001'` | `'0001'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCOSLSR == '1' then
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
            X{64}(t) = DirectReadTRCOSLSR();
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
            X{64}(t) = DirectReadTRCOSLSR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCOSLSR();
        end;
    end;
