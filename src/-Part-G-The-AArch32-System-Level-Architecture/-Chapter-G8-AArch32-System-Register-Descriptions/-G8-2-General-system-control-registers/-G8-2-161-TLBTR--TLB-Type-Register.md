##### ​G8.2.161
TLBTR, TLB Type Register

##### G8.2.161 TLBTR, TLB Type Register

The TLBTR characteristics are:

Purpose  
Provides information about the TLB implementation. The register must define whether the implementation provides separate instruction and data TLBs, or a unified TLB. Normally, the <span class="small">IMPLEMENTATION DEFINED</span> information in this register includes the number of lockable entries in the TLB.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to TLBTR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBTR is a 32-bit register.

###### Field descriptions

<div id="aarch32_tlbtr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b269?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b269" />

</div>

<span id="field_aarch32_tlbtr_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:1\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="field_aarch32_tlbtr_fieldset_0_nu">nU, bit \[0\]</span>  
Not Unified TLB. Indicates whether the implementation has a unified TLB.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **nU** | **Meaning**                         |
|--------|-------------------------------------|
| `'0'`  | Unified TLB.                        |
| `'1'`  | Separate Instruction and Data TLBs. |

Access to this field is RO.

###### Accessing TLBTR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0000'` | `'011'`  |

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
            R(t) = DirectReadTLBTR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadTLBTR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadTLBTR();
    end;
