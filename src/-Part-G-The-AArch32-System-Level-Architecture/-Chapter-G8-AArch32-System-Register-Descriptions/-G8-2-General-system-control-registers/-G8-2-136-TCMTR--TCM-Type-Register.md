##### ​G8.2.136
TCMTR, TCM Type Register

##### G8.2.136 TCMTR, TCM Type Register

The TCMTR characteristics are:

Purpose  
Provides information about the implementation of the TCM.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to TCMTR are <span class="small">UNDEFINED</span>.

If EL1 or above can use AArch32 then this register must be implemented.

<!-- -->

Attributes  
TCMTR is a 32-bit register.

###### Field descriptions

<div id="aarch32_tcmtr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa1d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa1d" />

</div>

<span id="field_aarch32_tcmtr_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing TCMTR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadTCMTR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadTCMTR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadTCMTR();
    end;
