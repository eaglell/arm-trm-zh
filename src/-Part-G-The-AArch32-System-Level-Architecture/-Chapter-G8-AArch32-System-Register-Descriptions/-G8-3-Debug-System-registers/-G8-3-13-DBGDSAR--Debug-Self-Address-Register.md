##### ​G8.3.13
DBGDSAR, Debug Self Address Register

##### G8.3.13 DBGDSAR, Debug Self Address Register

The DBGDSAR characteristics are:

Purpose  
In earlier versions of the Arm Architecture, this register defines the offset from the base address defined in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-12-DBGDRAR--Debug-ROM-Address-Register?lang=en#reg_aarch32_dbgdrar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-12-DBGDRAR--Debug-ROM-Address-Register?lang=en#reg_aarch32_dbgdrar">DBGDRAR</a> of the physical base address of the debug registers for the PE. Use of this register is deprecated.

<!-- -->

Configuration  
This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to DBGDSAR are <span class="small">UNDEFINED</span>.

DBGDSAR is a 64-bit register that can also be accessed as a 32-bit value. If it is accessed as a 32-bit register, bits \[31:0\] are read.

If EL1 cannot use AArch32, then the implementation of this register is <span class="small">OPTIONAL</span> and deprecated.

<!-- -->

Attributes  
DBGDSAR is a 64-bit register.

###### Field descriptions

<div id="aarch32_dbgdsar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a920?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a920" />

</div>

<span id="field_aarch32_dbgdsar_fieldset_0_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch32_DBGDSAR_fieldset_0_Reserved">Bits \[1:0\]</span>  
Reserved, RAZ.

This field indicates whether the debug self address offset is valid. For ARMv8, this field is always `'00'`, the offset is not valid.

###### Accessing DBGDSAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0010'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif Halted() && ConstrainUnpredictableBool(Unpredictable_IGNORETRAPINDEBUG) then
        R(t) = DirectReadDBGDSAR()[31:0];
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && MDSCR_EL1().TDCC == '1' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x05);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && DBGDSCRext().UDCCdis == '1' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x05);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDRA] != '00') then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (HCR().TGE == '1' || HDCR().[TDE,TDRA] != '00') then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDSAR()[31:0];
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDRA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDRA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDSAR()[31:0];
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDSAR()[31:0];
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGDSAR()[31:0];
    end;

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1110'`   | `'0010'` | `'0000'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif Halted() && ConstrainUnpredictableBool(Unpredictable_IGNORETRAPINDEBUG) then
        R(t, t2) = DirectReadDBGDSAR();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && MDSCR_EL1().TDCC == '1' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x0C);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && DBGDSCRext().UDCCdis == '1' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x0C);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (EffectiveTGEforEL0Traps() == '1' || MDCR_EL2().[TDE,TDRA] != '00') then
            AArch64_AArch32SystemAccessTrap(EL2, 0x0C);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (HCR().TGE == '1' || HDCR().[TDE,TDRA] != '00') then
            AArch32_TakeHypTrapException(0x0C);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x0C);
            end;
        else
            R(t, t2) = DirectReadDBGDSAR();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDRA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x0C);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDRA] != '00' then
            AArch32_TakeHypTrapException(0x0C);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x0C);
            end;
        else
            R(t, t2) = DirectReadDBGDSAR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x0C);
            end;
        else
            R(t, t2) = DirectReadDBGDSAR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t, t2) = DirectReadDBGDSAR();
    end;
