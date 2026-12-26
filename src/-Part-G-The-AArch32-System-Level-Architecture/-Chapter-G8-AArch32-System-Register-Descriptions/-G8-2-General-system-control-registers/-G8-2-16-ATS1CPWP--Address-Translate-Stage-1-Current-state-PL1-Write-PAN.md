##### ​G8.2.16
ATS1CPWP, Address Translate Stage 1 Current state PL1 Write
PAN

##### G8.2.16 ATS1CPWP, Address Translate Stage 1 Current state PL1 Write PAN

The ATS1CPWP characteristics are:

Purpose  
Performs a stage 1 address translation at PL1 and in the current Security state, where the value of PSTATE.PAN determines if a write to the location will generate a Permission fault for a privileged access.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32EL1 is implemented and FEAT_PAN2 is implemented. Otherwise, direct accesses to ATS1CPWP are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ATS1CPWP is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_ats1cpwp_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ef4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ef4" />

</div>

<span id="field_aarch32_ats1cpwp_fieldset_0_ia">IA, bits \[31:0\]</span>  
Input address for translation. The resulting address can be read from the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR</a>.

This System instruction takes a VA as input. If EL2 is implemented and enabled in the current Security state, the resulting address is the IPA that is the output address of the stage 1 translation. Otherwise, the resulting address is a PA.

###### Executing ATS1CPWP

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'1001'` | `'001'`  |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_PAN2)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch32_AT(R(t), TranslationStage_1, EL1, ATAccess_WritePAN);
        end;
    elsif PSTATE.EL == EL2 then
        AArch32_AT(R(t), TranslationStage_1, EL1, ATAccess_WritePAN);
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            AArch32_AT(R(t), TranslationStage_1, EL3, ATAccess_WritePAN);
        else
            AArch32_AT(R(t), TranslationStage_1, EL1, ATAccess_WritePAN);
        end;
    end;
