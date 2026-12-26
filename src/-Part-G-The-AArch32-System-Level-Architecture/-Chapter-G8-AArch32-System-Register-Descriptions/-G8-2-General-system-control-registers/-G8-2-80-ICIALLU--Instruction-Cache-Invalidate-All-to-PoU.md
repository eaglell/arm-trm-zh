##### ​G8.2.80
ICIALLU, Instruction Cache Invalidate All to PoU

##### G8.2.80 ICIALLU, Instruction Cache Invalidate All to PoU

The ICIALLU characteristics are:

Purpose  
Invalidate all instruction caches of the PE executing the instruction to the Point of Unification. If branch predictors are architecturally visible, also flush branch predictors.

<!-- -->

Configuration  
AArch32 System instruction ICIALLU performs the same function as AArch64 System instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-41-IC-IALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch64_ic_iallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-41-IC-IALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch64_ic_iallu">IC IALLU</a>.

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ICIALLU are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ICIALLU is a 32-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Rt\> is ignored.

###### Executing ICIALLU

The PE ignores the value of \<Rt\>. Software does not have to write a value to this register before issuing this instruction.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.FB is 1, at Non-secure EL1 this instruction executes as a <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis">ICIALLUIS</a>.

The following pseudocode describes traps which apply to the System instruction. For information about changes to the scope of the invalidation to the instruction under different conditions, see the relevant instruction in the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation?lang=en#shared_pseudocode_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation?lang=en#shared_pseudocode_aarch32">Pseudocode for AArch32 operation</a>.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0101'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !AArch32_CanTrapIC(CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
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
            if AArch32_TreatICAsNOP(CacheOp_Invalidate, CacheOpScope_PoU) then
                ExecuteAsNOP();
            else
                AArch32_IC(CacheOpScope_ALLU);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if !AArch32_CanTrapIC(CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        else
            if AArch32_TreatICAsNOP(CacheOp_Invalidate, CacheOpScope_PoU) then
                ExecuteAsNOP();
            else
                AArch32_IC(CacheOpScope_ALLU);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if AArch32_TreatICAsNOP(CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        else
            AArch32_IC(CacheOpScope_ALLU);
        end;
    end;
