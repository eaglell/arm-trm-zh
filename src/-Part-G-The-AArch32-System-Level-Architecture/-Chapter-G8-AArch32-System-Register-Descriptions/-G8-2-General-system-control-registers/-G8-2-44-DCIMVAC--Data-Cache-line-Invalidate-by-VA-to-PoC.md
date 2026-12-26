##### ​G8.2.44
DCIMVAC, Data Cache line Invalidate by VA to PoC

##### G8.2.44 DCIMVAC, Data Cache line Invalidate by VA to PoC

The DCIMVAC characteristics are:

Purpose  
Invalidate data or unified cache line by virtual address to PoC.

<!-- -->

Configuration  
AArch32 System instruction DCIMVAC performs the same function as AArch64 System instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-38-DC-IVAC--Data-or-unified-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_ivac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-38-DC-IVAC--Data-or-unified-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_ivac">DC IVAC</a>.

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DCIMVAC are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DCIMVAC is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_dcimvac_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e24?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e24" />

</div>

<span id="field_aarch32_dcimvac_fieldset_0_va">VA, bits \[31:0\]</span>  
Virtual address to use. No alignment restrictions apply to this VA.

###### Executing DCIMVAC

It is <span class="small">IMPLEMENTATION DEFINED</span> whether, when this instruction is executed, it can generate a watchpoint. If this instruction can generate a watchpoint this is prioritized in the same way as other watchpoints.

Execution of this instruction might require an address translation from VA to PA, and that translation might fault. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-7-AArch32-cache-and-branch-predictor-maintenance-instructions?lang=en#beidhfab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-7-AArch32-cache-and-branch-predictor-maintenance-instructions?lang=en#beidhfab">’AArch32 data cache maintenance instructions (DC*)’</a>.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0110'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !AArch32_CanTrapDC(CacheOp_Invalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TPCP == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TPC == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            if AArch32_TreatDCAsNOP(CacheOp_Invalidate, CacheOpScope_PoC) then
                ExecuteAsNOP();
            else
                AArch32_DC(R(t), CacheOp_Invalidate, CacheOpScope_PoC);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if !AArch32_CanTrapDC(CacheOp_Invalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        else
            if AArch32_TreatDCAsNOP(CacheOp_Invalidate, CacheOpScope_PoC) then
                ExecuteAsNOP();
            else
                AArch32_DC(R(t), CacheOp_Invalidate, CacheOpScope_PoC);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if AArch32_TreatDCAsNOP(CacheOp_Invalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        else
            AArch32_DC(R(t), CacheOp_Invalidate, CacheOpScope_PoC);
        end;
    end;
