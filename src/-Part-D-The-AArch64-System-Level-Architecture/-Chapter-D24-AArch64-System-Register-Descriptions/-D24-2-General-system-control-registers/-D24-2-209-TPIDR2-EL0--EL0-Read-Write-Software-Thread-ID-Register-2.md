##### ​D24.2.209
TPIDR2_EL0, EL0 Read/Write Software Thread ID Register 2

##### D24.2.209 TPIDR2_EL0, EL0 Read/Write Software Thread ID Register 2

The TPIDR2_EL0 characteristics are:

Purpose  
Provides a location where SME-aware software executing at EL0 can store thread identifying information, for context management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
This register is present only when FEAT_SME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDR2_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TPIDR2_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tpidr2_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7ba?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7ba" />

</div>

<span id="field_aarch64_tpidr2_el0_fieldset_0_threadid">ThreadID, bits \[63:0\]</span>  
Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TPIDR2_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TPIDR2_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0000'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SCR_EL3().EnTP2 == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().EnTP2 == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().EnTP2 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nTPIDR2_EL0 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnTP2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTPIDR2_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nTPIDR2_EL0 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnTP2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTPIDR2_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().EnTP2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTPIDR2_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTPIDR2_EL0();
    end;

###### `MSR TPIDR2_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0000'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SCR_EL3().EnTP2 == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().EnTP2 == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().EnTP2 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nTPIDR2_EL0 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnTP2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTPIDR2_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nTPIDR2_EL0 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnTP2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTPIDR2_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().EnTP2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTPIDR2_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTPIDR2_EL0(X{64}(t));
    end;
