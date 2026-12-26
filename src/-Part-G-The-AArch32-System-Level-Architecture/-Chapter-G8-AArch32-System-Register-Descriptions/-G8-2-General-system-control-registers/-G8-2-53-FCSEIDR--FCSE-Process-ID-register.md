##### ​G8.2.53
FCSEIDR, FCSE Process ID register

##### G8.2.53 FCSEIDR, FCSE Process ID register

The FCSEIDR characteristics are:

Purpose  
Identifies whether the Fast Context Switch Extension (FCSE) is implemented.

From Armv8.0, the FCSE is not implemented, so this register is RAZ/WI. Software can access this register to determine that the implementation does not include the FCSE.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to FCSEIDR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
FCSEIDR is a 32-bit register.

###### Field descriptions

<div id="aarch32_fcseidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b244?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b244" />

</div>

<span id="field_aarch32_fcseidr_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, RAZ/WI.

###### Accessing FCSEIDR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1101'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadFCSEIDR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadFCSEIDR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadFCSEIDR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1101'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            DirectWriteFCSEIDR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteFCSEIDR(R(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteFCSEIDR(R(t));
    end;
