##### ​G8.2.31
CP15DSB, Data Synchronization Barrier System instruction

##### G8.2.31 CP15DSB, Data Synchronization Barrier System instruction

The CP15DSB characteristics are:

Purpose  
Performs a Data Synchronization Barrier.

Arm deprecates any use of this System instruction, and strongly recommends that software use the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb">DSB</a> instruction instead.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to CP15DSB are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CP15DSB is a 32-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Rt\> is ignored.

###### Executing CP15DSB

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'1010'` | `'100'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && SCTLR_EL1().CP15BEN == '0' then
            Undefined();
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().CP15BEN == '0' then
            Undefined();
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && SCTLR().CP15BEN == '0' then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            CP15DSB();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif SCTLR().CP15BEN == '0' then
            Undefined();
        else
            CP15DSB();
        end;
    elsif PSTATE.EL == EL2 then
        if HSCTLR().CP15BEN == '0' then
            Undefined();
        else
            CP15DSB();
        end;
    elsif PSTATE.EL == EL3 then
        if SCTLR().CP15BEN == '0' then
            Undefined();
        else
            CP15DSB();
        end;
    end;
