##### ​C5.3.41
IC IALLU, Instruction Cache Invalidate All to PoU

##### C5.3.41 IC IALLU, Instruction Cache Invalidate All to PoU

The IC IALLU characteristics are:

Purpose  
Invalidate all instruction caches of the PE executing the instruction to the Point of Unification.

<!-- -->

Configuration  
AArch64 System instruction IC IALLU performs the same function as AArch32 System instruction <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu">ICIALLU</a>.

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to IC IALLU are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
IC IALLU is a 64-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

###### Executing IC IALLU

The Rt field should be set to `'11111'`. If the Rt field is not set to `'11111'`, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction behaves as if the Rt field is set to `'11111'`.

This system instruction is an alias of the SYS instruction.

The following pseudocode describes traps which apply to the System instruction. For information about changes to the scope of the invalidation to the instruction under different conditions, see `AArch64_IC()` in the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation?lang=en#shared_pseudocode_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation?lang=en#shared_pseudocode_aarch64">Pseudocode for AArch64 operation</a>.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `IC IALLU{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'000'` | `'0111'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if !AArch64_CanTrapIC(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        elsif EL2Enabled() && HCR_EL2().TPU == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && HCR_EL2().TOCU == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().ICIALLU == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            if AArch64_TreatICAsNOP(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
                ExecuteAsNOP();
            else
                AArch64_IC(CacheOpScope_ALLU);
            end;
        end;
    elsif PSTATE.EL == EL2 then
        if !AArch64_CanTrapIC(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        else
            if AArch64_TreatICAsNOP(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
                ExecuteAsNOP();
            else
                AArch64_IC(CacheOpScope_ALLU);
            end;
        end;
    elsif PSTATE.EL == EL3 then
        if AArch64_TreatICAsNOP(CacheType_Instruction, CacheOp_Invalidate, CacheOpScope_PoU) then
            ExecuteAsNOP();
        else
            AArch64_IC(CacheOpScope_ALLU);
        end;
    end;
