##### ​D24.5.50
SPMSELR_EL0, System Performance Monitors Select Register

##### D24.5.50 SPMSELR_EL0, System Performance Monitors Select Register

The SPMSELR_EL0 characteristics are:

Purpose  
Selects the System PMU and event counter registers to access.

<!-- -->

Configuration  
This register is present only when FEAT_SPMU is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMSELR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SPMSELR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_spmselr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afb0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afb0" />

</div>

<span id="field_aarch64_spmselr_el0_fieldset_0_reserved">Bits \[63:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmselr_el0_fieldset_0_syspmusel">SYSPMUSEL, bits \[9:4\]</span>  
System PMU Select. Selects a System PMU \<s\> to access.

Values `0x20` to `0x3F` are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_SPMSELR_EL0_fieldset_0_Reserved">Bits \[3:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmselr_el0_fieldset_0_bank">BANK, bits \[1:0\]</span>  
System PMU bank access control. Selects a bank of 16 System PMU event counters and related controls to access.

| **BANK** | **Meaning**                     |
|----------|---------------------------------|
| `'00'`   | Select event counters 0 to 15.  |
| `'01'`   | Select event counters 16 to 31. |
| `'10'`   | Select event counters 32 to 47. |
| `'11'`   | Select event counters 48 to 63. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SPMSELR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPMSELR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'011'` | `'1001'` | `'1100'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if MDSCR_EL1().EnSPM == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMSELR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMSELR_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMSELR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMSELR_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMSELR_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPMSELR_EL0();
    end;

###### `MSR SPMSELR_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'011'` | `'1001'` | `'1100'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if MDSCR_EL1().EnSPM == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nSPMSELR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMSELR_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nSPMSELR_EL0 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMSELR_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMSELR_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteSPMSELR_EL0(X{64}(t));
    end;
