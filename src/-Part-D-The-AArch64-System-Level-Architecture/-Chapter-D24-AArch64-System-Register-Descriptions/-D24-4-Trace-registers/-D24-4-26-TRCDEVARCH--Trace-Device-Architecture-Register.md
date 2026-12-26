##### ​D24.4.26
TRCDEVARCH, Trace Device Architecture Register

##### D24.4.26 TRCDEVARCH, Trace Device Architecture Register

The TRCDEVARCH characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
AArch64 System register TRCDEVARCH bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch">TRCDEVARCH[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCDEVARCH are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCDEVARCH is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcdevarch_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a44f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a44f" />

</div>

<span id="field_aarch64_trcdevarch_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcdevarch_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Defines the architect of the component. For Trace, this is Arm Limited.

Bits \[31:28\] are the JEP106 continuation code, `'0100'`.

Bits \[27:21\] are the JEP106 identification code, `'0111011'`.

Reads as `'01000111011'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcdevarch_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the TRCDEVARCH register provides architecture information.

Reads as `'1'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcdevarch_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Revision. Defines the architecture revision of the component.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **REVISION** | **Meaning**            |
|--------------|------------------------|
| `'0000'`     | ETEv1.0, FEAT_ETE.     |
| `'0001'`     | ETEv1.1, FEAT_ETEv1p1. |
| `'0010'`     | ETEv1.2, FEAT_ETEv1p2. |
| `'0011'`     | ETEv1.3, FEAT_ETEv1p3. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcdevarch_fieldset_0_archver">ARCHVER, bits \[15:12\]</span>  
Architecture Version. Defines the architecture version of the component.

| **ARCHVER** | **Meaning** |
|-------------|-------------|
| `'0101'`    | ETEv1.      |

ARCHVER and ARCHPART are also defined as a single field, ARCHID, so that ARCHVER is ARCHID\[15:12\].

This field reads as `0x5`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcdevarch_fieldset_0_archpart">ARCHPART, bits \[11:0\]</span>  
Architecture Part. Defines the architecture of the component.

| **ARCHPART** | **Meaning**                |
|--------------|----------------------------|
| `0xA13`      | Arm PE trace architecture. |

ARCHVER and ARCHPART are also defined as a single field, ARCHID, so that ARCHPART is ARCHID\[11:0\].

This field reads as `0xA13`.

Access to this field is RO.

###### Accessing TRCDEVARCH

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCDEVARCH`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0111'` | `'1111'` | `'110'` |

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
            X{64}(t) = DirectReadTRCDEVARCH();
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
            X{64}(t) = DirectReadTRCDEVARCH();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCDEVARCH();
        end;
    end;
