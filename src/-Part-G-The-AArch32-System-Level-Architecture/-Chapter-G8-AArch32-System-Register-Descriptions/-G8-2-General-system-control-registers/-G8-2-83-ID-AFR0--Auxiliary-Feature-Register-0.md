##### ​G8.2.83
ID_AFR0, Auxiliary Feature Register 0

##### G8.2.83 ID_AFR0, Auxiliary Feature Register 0

The ID_AFR0 characteristics are:

Purpose  
Provides information about the <span class="small">IMPLEMENTATION DEFINED</span> features of the PE in AArch32 state.

Must be interpreted with the Main ID Register, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-113-MIDR--Main-ID-Register?lang=en#reg_aarch32_midr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-113-MIDR--Main-ID-Register?lang=en#reg_aarch32_midr">MIDR</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_AFR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-99-ID-AFR0-EL1--AArch32-Auxiliary-Feature-Register-0?lang=en#reg_aarch64_id_afr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-99-ID-AFR0-EL1--AArch32-Auxiliary-Feature-Register-0?lang=en#reg_aarch64_id_afr0_el1">ID_AFR0_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_AFR0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_AFR0 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_afr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab83?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab83" />

</div>

<span id="field_aarch32_id_afr0_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_id_afr0_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[15:12\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="field_AArch32_ID_AFR0_fieldset_0_IMPLEMENTATION_DEFINED"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[11:8\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[7:4\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[3:0\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing ID_AFR0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0001'` | `'011'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_AFR0();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_AFR0();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_AFR0();
    end;
