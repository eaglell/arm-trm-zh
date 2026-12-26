##### ​G8.2.98
ID_MMFR5, Memory Model Feature Register 5

##### G8.2.98 ID_MMFR5, Memory Model Feature Register 5

The ID_MMFR5 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_MMFR5 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-114-ID-MMFR5-EL1--AArch32-Memory-Model-Feature-Register-5?lang=en#reg_aarch64_id_mmfr5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-114-ID-MMFR5-EL1--AArch32-Memory-Model-Feature-Register-5?lang=en#reg_aarch64_id_mmfr5_el1">ID_MMFR5_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_MMFR5 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_MMFR5 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_mmfr5_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0fd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0fd" />

</div>

<span id="field_aarch32_id_mmfr5_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_id_mmfr5_fieldset_0_ntlbpa">nTLBPA, bits \[7:4\]</span>  
Indicates support for intermediate caching of translation table walks.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **nTLBPA** | **Meaning**                                                                                                    |
|------------|----------------------------------------------------------------------------------------------------------------|
| `'0000'`   | The intermediate caching of translation table walks might include non-coherent physical translation caches.    |
| `'0001'`   | The intermediate caching of translation table walks does not include non-coherent physical translation caches. |

Non-coherent physical translation caches are non-coherent caches of previous valid translation table entries since the last completed relevant TLBI applicable to the PE, where either:

- The caching is indexed by the physical address of the location holding the translation table entry.
- The caching is used for stage 1 translations and is indexed by the intermediate physical address of the location holding the translation table entry.

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ntlbpa">FEAT_nTLBPA</a> implements the functionality identified by the value `'0001'`.

From Armv8.0, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_mmfr5_fieldset_0_ets">ETS, bits \[3:0\]</span>  
Indicates support for Enhanced Translation Synchronization.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ETS**          | **Meaning**                                            |
|------------------|--------------------------------------------------------|
| `'0000'..'0001'` | Enhanced Translation Synchronization is not supported. |
| `'0010'`         | FEAT_ETS2 is implemented.                              |
| `'0011'`         | FEAT_ETS3 is implemented.                              |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_ets2">FEAT_ETS2</a> implements the functionality identified by the value `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ets3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ets3">FEAT_ETS3</a> implements the functionality identified by the value `'0011'`.

From Armv8.8, the values `'0000'` and `'0001'` are not permitted.

From Armv9.5, the value `'0010'` is not permitted.

Access to this field is RO.

###### Accessing ID_MMFR5

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0011'` | `'110'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_MMFR5()) || ImpDefBool("ID_MMFR5 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_MMFR5()) || ImpDefBool("ID_MMFR5 trapped by HCR.TID3")) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_MMFR5();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_MMFR5();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_MMFR5();
    end;
