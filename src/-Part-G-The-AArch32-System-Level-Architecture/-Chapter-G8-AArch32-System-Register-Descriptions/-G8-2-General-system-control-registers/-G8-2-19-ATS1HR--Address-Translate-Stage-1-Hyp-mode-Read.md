##### ​G8.2.19
ATS1HR, Address Translate Stage 1 Hyp mode Read

##### G8.2.19 ATS1HR, Address Translate Stage 1 Hyp mode Read

The ATS1HR characteristics are:

Purpose  
Performs stage 1 address translation as defined for PL2 and the Non-secure state, with permissions as if reading from the given virtual address.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to ATS1HR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ATS1HR is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_ats1hr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab30?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab30" />

</div>

<span id="field_aarch32_ats1hr_fieldset_0_ia">IA, bits \[31:0\]</span>  
Input address for translation. The resulting address can be read from the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR</a>.

This System instruction takes a VA as input. The resulting address is the PA that is the output address of the translation.

###### Executing ATS1HR

If this instruction is executed in a Secure privileged mode other than Monitor mode, then the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.
- The instruction is treated as a NOP.
- The instruction executes as if it had been executed in Monitor mode.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0111'` | `'1000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        AArch32_AT(R(t), TranslationStage_1, EL2, ATAccess_Read);
    elsif PSTATE.EL == EL3 then
        AArch32_AT(R(t), TranslationStage_1, EL2, ATAccess_Read);
    end;
