##### ​G8.2.21
BPIALL, Branch Predictor Invalidate All

##### G8.2.21 BPIALL, Branch Predictor Invalidate All

The BPIALL characteristics are:

Purpose  
Invalidate all entries from branch predictors.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to BPIALL are <span class="small">UNDEFINED</span>.

In an implementation where the branch predictors are architecturally invisible, this instruction can execute as a NOP.

<!-- -->

Attributes  
BPIALL is a 32-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Rt\> is ignored.

###### Executing BPIALL

The PE ignores the value of \<Rt\>. Software does not have to write a value to this register before issuing this instruction.

When <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.FB is 1, at Non-secure EL1 this instruction executes as a <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-22-BPIALLIS--Branch-Predictor-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_bpiallis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-22-BPIALLIS--Branch-Predictor-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_bpiallis">BPIALLIS</a>.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0101'` | `'110'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().FB == '1' then
            BPIALLIS();
        else
            BPIALL();
        end;
    elsif PSTATE.EL == EL2 then
        BPIALL();
    elsif PSTATE.EL == EL3 then
        BPIALL();
    end;
