##### ​G8.2.39
DCCIMVAC, Data Cache line Clean and Invalidate by VA to
PoC

##### G8.2.39 DCCIMVAC, Data Cache line Clean and Invalidate by VA to PoC

The DCCIMVAC characteristics are:

Purpose  
Clean and Invalidate data or unified cache line by virtual address to PoC.

<!-- -->

Configuration  
AArch32 System instruction DCCIMVAC performs the same function as AArch64 System instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-21-DC-CIVAC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_civac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-21-DC-CIVAC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_civac">DC CIVAC</a>.

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DCCIMVAC are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DCCIMVAC is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_dccimvac_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa74?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa74" />

</div>

<span id="field_aarch32_dccimvac_fieldset_0_va">VA, bits \[31:0\]</span>  
Virtual address to use. No alignment restrictions apply to this VA.

###### Executing DCCIMVAC

Execution of this instruction might require an address translation from VA to PA, and that translation might fault.

For more information about faults, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-1-Types-of-MMU-faults?lang=en#chdijgii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-1-Types-of-MMU-faults?lang=en#chdijgii">‘Permission fault’</a>.

For more information about data cache maintenance instructions, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-7-AArch32-cache-and-branch-predictor-maintenance-instructions?lang=en#beidhfab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-7-AArch32-cache-and-branch-predictor-maintenance-instructions?lang=en#beidhfab">’AArch32 data cache maintenance instructions (DC*)’</a>.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'1110'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !AArch32_CanTrapDC(CacheOp_CleanInvalidate, CacheOpScope_PoC) then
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
            if AArch32_TreatDCAsNOP(CacheOp_CleanInvalidate, CacheOpScope_PoC) then
                ExecuteAsNOP();
            else
                AArch32_DC(R(t), CacheOp_CleanInvalidate, CacheOpScope_PoC);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if !AArch32_CanTrapDC(CacheOp_CleanInvalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        else
            if AArch32_TreatDCAsNOP(CacheOp_CleanInvalidate, CacheOpScope_PoC) then
                ExecuteAsNOP();
            else
                AArch32_DC(R(t), CacheOp_CleanInvalidate, CacheOpScope_PoC);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if AArch32_TreatDCAsNOP(CacheOp_CleanInvalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        else
            AArch32_DC(R(t), CacheOp_CleanInvalidate, CacheOpScope_PoC);
        end;
    end;
