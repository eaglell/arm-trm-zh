##### ​G8.2.125
RVBAR, Reset Vector Base Address Register

##### G8.2.125 RVBAR, Reset Vector Base Address Register

The RVBAR characteristics are:

Purpose  
If EL3 is not implemented, contains the <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in AArch32 state.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to RVBAR are <span class="small">UNDEFINED</span>.

This register is implemented only if the highest Exception level implemented is capable of using AArch32, and is not EL3.

<!-- -->

Attributes  
RVBAR is a 32-bit register.

###### Field descriptions

<div id="aarch32_rvbar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aed4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aed4" />

</div>

<span id="field_aarch32_rvbar_fieldset_0_resetaddress">ResetAddress, bits \[31:1\]</span>  
Bits \[31:1\] of the <span class="small">IMPLEMENTATION DEFINED</span> address that execution starts from after reset when executing in 32-bit state.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_rvbar_fieldset_0_reserved">Bit \[0\]</span>  
Reserved, <span class="small">RES1</span>.

###### Accessing RVBAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0000'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsHighestEL(EL1) then
            R(t) = DirectReadRVBAR();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if IsHighestEL(EL2) then
            R(t) = DirectReadRVBAR();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadMVBAR();
    end;
