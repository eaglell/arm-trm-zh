##### ​D24.4.41
TRCIDR6, Trace ID Register 6

##### D24.4.41 TRCIDR6, Trace ID Register 6

The TRCIDR6 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
AArch64 System register TRCIDR6 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-39-TRCIDR6--Trace-ID-Register-6?lang=en#reg_ext_trcidr6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-39-TRCIDR6--Trace-ID-Register-6?lang=en#reg_ext_trcidr6">TRCIDR6[31:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIDR6 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCIDR6 is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcidr6_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898a0?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898a0" />

</div>

<span id="field_aarch64_trcidr6_fieldset_0_reserved">Bits \[63:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_trcidr6_fieldset_0_exlevel_rl_el2">EXLEVEL_RL_EL2, bit \[2\]</span>  
Indicates if Realm EL2 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_RL_EL2** | **Meaning**                   |
|--------------------|-------------------------------|
| `'0'`              | Realm EL2 is not implemented. |
| `'1'`              | Realm EL2 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr6_fieldset_0_exlevel_rl_el1">EXLEVEL_RL_EL1, bit \[1\]</span>  
Indicates if Realm EL1 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_RL_EL1** | **Meaning**                   |
|--------------------|-------------------------------|
| `'0'`              | Realm EL1 is not implemented. |
| `'1'`              | Realm EL1 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_trcidr6_fieldset_0_exlevel_rl_el0">EXLEVEL_RL_EL0, bit \[0\]</span>  
Indicates if Realm EL0 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_RL_EL0** | **Meaning**                   |
|--------------------|-------------------------------|
| `'0'`              | Realm EL0 is not implemented. |
| `'1'`              | Realm EL0 is implemented.     |

Access to this field is RO.

###### Accessing TRCIDR6

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCIDR6`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'001'` | `'0000'` | `'1110'` | `'111'` |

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
            X{64}(t) = DirectReadTRCIDR6();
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
            X{64}(t) = DirectReadTRCIDR6();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCIDR6();
        end;
    end;
