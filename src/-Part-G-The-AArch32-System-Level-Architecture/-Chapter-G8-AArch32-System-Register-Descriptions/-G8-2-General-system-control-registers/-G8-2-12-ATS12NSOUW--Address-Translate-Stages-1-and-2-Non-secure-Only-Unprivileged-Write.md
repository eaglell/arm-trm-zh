##### ​G8.2.12
ATS12NSOUW, Address Translate Stages 1 and 2 Non-secure Only
Unprivileged Write

##### G8.2.12 ATS12NSOUW, Address Translate Stages 1 and 2 Non-secure Only Unprivileged Write

The ATS12NSOUW characteristics are:

Purpose  
Performs stage 1 and 2 address translations as defined for PL0 and the Non-secure state, with permissions as if writing to the given virtual address.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to ATS12NSOUW are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ATS12NSOUW is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_ats12nsouw_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b37c?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b37c" />

</div>

<span id="field_aarch32_ats12nsouw_fieldset_0_ia">IA, bits \[31:0\]</span>  
Input address for translation. The resulting address can be read from the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR</a>.

This System instruction takes a VA as input. The resulting address is the PA that is the output address of the stage 2 translation.

###### Executing ATS12NSOUW

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'1000'` | `'111'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        AArch32_AT(R(t), TranslationStage_12, EL0, ATAccess_Write);
    elsif PSTATE.EL == EL3 then
        AArch32_AT(R(t), TranslationStage_12, EL0, ATAccess_Write);
    end;
