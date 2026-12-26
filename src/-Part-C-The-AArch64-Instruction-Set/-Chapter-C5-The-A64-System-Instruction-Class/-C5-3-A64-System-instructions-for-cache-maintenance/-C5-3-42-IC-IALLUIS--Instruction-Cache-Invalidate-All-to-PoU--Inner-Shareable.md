##### ​C5.3.42
IC IALLUIS, Instruction Cache Invalidate All to PoU, Inner
Shareable

##### C5.3.42 IC IALLUIS, Instruction Cache Invalidate All to PoU, Inner Shareable

The IC IALLUIS characteristics are:

Purpose  
Invalidate all instruction caches in the Inner Shareable domain of the PE executing the instruction to the Point of Unification.

<!-- -->

Configuration  
AArch64 System instruction IC IALLUIS performs the same function as AArch32 System instruction <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis">ICIALLUIS</a>.

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to IC IALLUIS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
IC IALLUIS is a 64-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

###### Executing IC IALLUIS

The Rt field should be set to `'11111'`. If the Rt field is not set to `'11111'`, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction behaves as if the Rt field is set to `'11111'`.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `IC IALLUIS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'000'` | `'0111'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !AArch64_CanTrapIC(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        elsif EL2Enabled() && HCR_EL2().TPU == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && HCR_EL2().TICAB == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().ICIALLUIS == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            if AArch64_TreatICAsNOP(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
                ExecuteAsNOP();
            else
                AArch64_IC(CacheOpScope_ALLUIS);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if !AArch64_CanTrapIC(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        else
            if AArch64_TreatICAsNOP(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
                ExecuteAsNOP();
            else
                AArch64_IC(CacheOpScope_ALLUIS);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if AArch64_TreatICAsNOP(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        else
            AArch64_IC(CacheOpScope_ALLUIS);
        end;
    end;
