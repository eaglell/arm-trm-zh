##### ​G8.2.164
TPIDRURW, PL0 Read/Write Software Thread ID Register

##### G8.2.164 TPIDRURW, PL0 Read/Write Software Thread ID Register

The TPIDRURW characteristics are:

Purpose  
Provides a location where software executing at EL0 can store thread identifying information, for OS management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
This register is banked between TPIDRURW and TPIDRURW_S and TPIDRURW_NS.

AArch32 System register TPIDRURW bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-210-TPIDR-EL0--EL0-Read-Write-Software-Thread-ID-Register?lang=en#reg_aarch64_tpidr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-210-TPIDR-EL0--EL0-Read-Write-Software-Thread-ID-Register?lang=en#reg_aarch64_tpidr_el0">TPIDR_EL0[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to TPIDRURW are <span class="small">UNDEFINED</span>.

> #### Note
>
> The PE never updates this register.

<!-- -->

Attributes  
TPIDRURW is a 32-bit register.

This register has the following instances:

- TPIDRURW, when EL3 is not implemented or FEAT_AA64 is implemented.
- TPIDRURW_S, when FEAT_AA32EL3 is implemented.
- TPIDRURW_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_tpidrurw_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a141?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a141" />

</div>

<span id="field_aarch32_tpidrurw_fieldset_0_tid">TID, bits \[31:0\]</span>  
Thread ID. Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TPIDRURW

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1101'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDR_EL0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        else
            R(t) = DirectReadTPIDRURW();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadTPIDRURW_NS();
        else
            R(t) = DirectReadTPIDRURW();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadTPIDRURW_NS();
        else
            R(t) = DirectReadTPIDRURW();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadTPIDRURW_S();
        else
            R(t) = DirectReadTPIDRURW_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1101'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TPIDR_EL0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        else
            DirectWriteTPIDRURW(R(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteTPIDRURW_NS(R(t));
        else
            DirectWriteTPIDRURW(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteTPIDRURW_NS(R(t));
        else
            DirectWriteTPIDRURW(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWriteTPIDRURW_S(R(t));
        else
            DirectWriteTPIDRURW_NS(R(t));
        end;
    end;
