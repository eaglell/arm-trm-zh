##### ​D24.4.45
TRCIMSPEC0, Trace IMP DEF Register 0

##### D24.4.45 TRCIMSPEC0, Trace IMP DEF Register 0

The TRCIMSPEC0 characteristics are:

Purpose  
TRCIMSPEC0 shows the presence of any <span class="small">IMPLEMENTATION DEFINED</span> features, and provides an interface to enable the features that are provided.

<!-- -->

Configuration  
AArch64 System register TRCIMSPEC0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-43-TRCIMSPEC0--Trace-IMP-DEF-Register-0?lang=en#reg_ext_trcimspec0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-43-TRCIMSPEC0--Trace-IMP-DEF-Register-0?lang=en#reg_ext_trcimspec0">TRCIMSPEC0[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIMSPEC0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIMSPEC0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcimspec0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af2b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af2b" />

</div>

<span id="field_aarch64_trcimspec0_fieldset_0_reserved">Bits \[63:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcimspec0_fieldset_0_en">EN, bits \[7:4\]</span>  
<span id="field_aarch64_trcimspec0_fieldset_0_en_en">When TRCIMSPEC0.SUPPORT != `'0000'`:</span>  
Enable. Controls whether the <span class="small">IMPLEMENTATION DEFINED</span> features are enabled.

| **EN**   | **Meaning**                                                                                                                                                                                        |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | The <span class="small">IMPLEMENTATION DEFINED</span> features are not enabled. The trace unit must behave as if the <span class="small">IMPLEMENTATION DEFINED</span> features are not supported. |
| `'0001'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0010'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0011'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0100'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0101'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0110'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0111'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1000'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1001'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1010'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1011'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1100'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1101'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1110'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1111'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0000'`.

<span id="field_aarch64_trcimspec0_fieldset_0_en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcimspec0_fieldset_0_support">SUPPORT, bits \[3:0\]</span>  
Indicates whether the implementation supports <span class="small">IMPLEMENTATION DEFINED</span> features.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SUPPORT** | **Meaning**                                                                  |
|-------------|------------------------------------------------------------------------------|
| `'0000'`    | No <span class="small">IMPLEMENTATION DEFINED</span> features are supported. |
| `'0001'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0010'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0011'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0100'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0101'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0110'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0111'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1000'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1001'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1010'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1011'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1100'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1101'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1110'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1111'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |

Use of nonzero values requires written permission from Arm.

Access to this field is RO.

###### Accessing TRCIMSPEC0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCIMSPEC0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0000'` | `'111'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCIMSPECn == '1' then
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
            X{64}(t) = DirectReadTRCIMSPEC0();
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
            X{64}(t) = DirectReadTRCIMSPEC0();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIMSPEC0();
        end;
    end;

###### `MSR TRCIMSPEC0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'0000'` | `'111'` |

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
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRCIMSPECn == '1' then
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
            DirectWriteTRCIMSPEC0(X{64}(t));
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
            DirectWriteTRCIMSPEC0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCIMSPEC0(X{64}(t));
        end;
    end;
