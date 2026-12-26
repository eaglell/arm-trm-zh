##### ​D24.4.33
TRCIDR10, Trace ID Register 10

##### D24.4.33 TRCIDR10, Trace ID Register 10

The TRCIDR10 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
AArch64 System register TRCIDR10 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-31-TRCIDR10--Trace-ID-Register-10?lang=en#reg_ext_trcidr10" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-31-TRCIDR10--Trace-ID-Register-10?lang=en#reg_ext_trcidr10">TRCIDR10[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIDR10 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIDR10 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcidr10_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a05e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a05e" />

</div>

<span id="field_aarch64_trcidr10_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcidr10_fieldset_0_nump1key">NUMP1KEY, bits \[31:0\]</span>  
<span id="field_aarch64_trcidr10_fieldset_0_nump1key_nump1key">When TRCIDR0.TRCDATA != `'00'`:</span>  
Indicates the number of P1 right-hand keys. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_aarch64_trcidr10_fieldset_0_nump1key_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCIDR10

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCIDR10`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0010'` | `'110'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCID == '1' then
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
            X{64}(t) = DirectReadTRCIDR10();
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
            X{64}(t) = DirectReadTRCIDR10();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIDR10();
        end;
    end;
