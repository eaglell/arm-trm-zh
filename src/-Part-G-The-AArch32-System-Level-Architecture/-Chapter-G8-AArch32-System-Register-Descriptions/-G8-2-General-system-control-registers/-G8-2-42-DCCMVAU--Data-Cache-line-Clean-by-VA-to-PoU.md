##### ​G8.2.42
DCCMVAU, Data Cache line Clean by VA to PoU

##### G8.2.42 DCCMVAU, Data Cache line Clean by VA to PoU

The DCCMVAU characteristics are:

Purpose  
Clean data or unified cache line by virtual address to PoU.

<!-- -->

Configuration  
AArch32 System instruction DCCMVAU performs the same function as AArch64 System instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-29-DC-CVAU--Data-or-unified-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch64_dc_cvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-29-DC-CVAU--Data-or-unified-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch64_dc_cvau">DC CVAU</a>.

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DCCMVAU are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DCCMVAU is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_dccmvau_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0de?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0de" />

</div>

<span id="field_aarch32_dccmvau_fieldset_0_va">VA, bits \[31:0\]</span>  
Virtual address to use. No alignment restrictions apply to this VA.

###### Executing DCCMVAU

Execution of this instruction might require an address translation from VA to PA, and that translation might fault. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-7-AArch32-cache-and-branch-predictor-maintenance-instructions?lang=en#beidhfab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-7-AArch32-cache-and-branch-predictor-maintenance-instructions?lang=en#beidhfab">’AArch32 data cache maintenance instructions (DC*)’</a>.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'1011'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TPU == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TOCU == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TPU == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR2().TOCU == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch32_DC(R(t), CacheOp_Clean, CacheOpScope_PoU);
        end;
    elsif PSTATE.EL == EL2 then
        AArch32_DC(R(t), CacheOp_Clean, CacheOpScope_PoU);
    elsif PSTATE.EL == EL3 then
        AArch32_DC(R(t), CacheOp_Clean, CacheOpScope_PoU);
    end;
