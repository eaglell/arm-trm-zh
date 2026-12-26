##### ​G8.2.162
TPIDRPRW, PL1 Software Thread ID Register

##### G8.2.162 TPIDRPRW, PL1 Software Thread ID Register

The TPIDRPRW characteristics are:

Purpose  
Provides a location where software executing at EL1 or higher can store thread identifying information that is not visible to software executing at EL0, for OS management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
This register is banked between TPIDRPRW and TPIDRPRW_S and TPIDRPRW_NS.

AArch32 System register TPIDRPRW bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-211-TPIDR-EL1--EL1-Software-Thread-ID-Register?lang=en#reg_aarch64_tpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-211-TPIDR-EL1--EL1-Software-Thread-ID-Register?lang=en#reg_aarch64_tpidr_el1">TPIDR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to TPIDRPRW are <span class="small">UNDEFINED</span>.

> #### Note
>
> The PE never updates this register.

<!-- -->

Attributes  
TPIDRPRW is a 32-bit register.

This register has the following instances:

- TPIDRPRW, when EL3 is not implemented or FEAT_AA64 is implemented.
- TPIDRPRW_S, when FEAT_AA32EL3 is implemented.
- TPIDRPRW_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_tpidrprw_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afa3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afa3" />

</div>

<span id="field_aarch32_tpidrprw_fieldset_0_tid">TID, bits \[31:0\]</span>  
Thread ID. Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TPIDRPRW

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1101'` | `'0000'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadTPIDRPRW_NS();
        else
            R(t) = DirectReadTPIDRPRW();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadTPIDRPRW_NS();
        else
            R(t) = DirectReadTPIDRPRW();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadTPIDRPRW_S();
        else
            R(t) = DirectReadTPIDRPRW_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1101'` | `'0000'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteTPIDRPRW_NS(R(t));
        else
            DirectWriteTPIDRPRW(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWriteTPIDRPRW_NS(R(t));
        else
            DirectWriteTPIDRPRW(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWriteTPIDRPRW_S(R(t));
        else
            DirectWriteTPIDRPRW_NS(R(t));
        end;
    end;
