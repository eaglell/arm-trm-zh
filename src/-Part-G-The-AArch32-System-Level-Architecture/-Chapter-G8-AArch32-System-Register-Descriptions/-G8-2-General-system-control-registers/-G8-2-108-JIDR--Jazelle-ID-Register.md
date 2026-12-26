##### ​G8.2.108
JIDR, Jazelle ID Register

##### G8.2.108 JIDR, Jazelle ID Register

The JIDR characteristics are:

Purpose  
A Jazelle register, which identified the Jazelle architecture version.

<!-- -->

Configuration  
This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to JIDR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
JIDR is a 32-bit register.

###### Field descriptions

<div id="aarch32_jidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1f0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1f0" />

</div>

<span id="field_aarch32_jidr_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, RAZ.

###### Accessing JIDR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'111'`  | `'0000'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if ImpDefBool("JIDR UNDEFINED at EL0") then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && HCR_EL2().TID0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID0 == '1' then
            AArch32_TakeHypTrapException(0x05);
        else
            R(t) = DirectReadJIDR();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID0 == '1' then
            AArch32_TakeHypTrapException(0x05);
        else
            R(t) = DirectReadJIDR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadJIDR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadJIDR();
    end;
