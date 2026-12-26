##### ​G8.2.23
BPIMVA, Branch Predictor Invalidate by VA

##### G8.2.23 BPIMVA, Branch Predictor Invalidate by VA

The BPIMVA characteristics are:

Purpose  
Invalidate virtual address from branch predictors.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to BPIMVA are <span class="small">UNDEFINED</span>.

In an implementation where the branch predictors are architecturally invisible, this instruction can execute as a NOP.

<!-- -->

Attributes  
BPIMVA is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_bpimva_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c83?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c83" />

</div>

<span id="field_aarch32_bpimva_fieldset_0_va">VA, bits \[31:0\]</span>  
Virtual address to use.

###### Executing BPIMVA

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0101'` | `'111'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            BPIMVA(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        BPIMVA(R(t));
    elsif PSTATE.EL == EL3 then
        BPIMVA(R(t));
    end;
