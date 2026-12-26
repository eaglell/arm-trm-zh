##### ​G8.2.27
CLIDR, Cache Level ID Register

##### G8.2.27 CLIDR, Cache Level ID Register

The CLIDR characteristics are:

Purpose  
Identifies the type of cache, or caches, that are implemented at each level and can be managed using the architected cache maintenance instructions that operate by set/way or operate on the entire cache at each cache level, up to a maximum of seven levels. Also identifies the Level of Coherence (LoC) and Level of Unification (LoU) for the cache hierarchy.

<!-- -->

Configuration  
AArch32 System register CLIDR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-32-CLIDR-EL1--Cache-Level-ID-Register?lang=en#reg_aarch64_clidr_el1">CLIDR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to CLIDR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CLIDR is a 32-bit register.

###### Field descriptions

<div id="aarch32_clidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89999?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89999" />

</div>

<span id="field_aarch32_clidr_fieldset_0_icb">ICB, bits \[31:30\]</span>  
Inner cache boundary. This field indicates the boundary for caching Inner Cacheable memory regions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ICB** | **Meaning**                                    |
|---------|------------------------------------------------|
| `'00'`  | Not disclosed by this mechanism.               |
| `'01'`  | L1 cache is the highest Inner Cacheable level. |
| `'10'`  | L2 cache is the highest Inner Cacheable level. |
| `'11'`  | L3 cache is the highest Inner Cacheable level. |

Access to this field is RO.

<!-- -->

<span id="field_aarch32_clidr_fieldset_0_louu">LoUU, bits \[29:27\]</span>  
Level of Unification Uniprocessor for the cache hierarchy.

For a description of the values of this field, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state?lang=en#beijgaia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state?lang=en#beijgaia">Terminology for Clean, Invalidate, and Clean and Invalidate instructions</a>.

> #### Note
>
> This field does not describe the requirements for instruction cache invalidation. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR</a>.DIC.

> #### Note
>
> When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb">FEAT_S2FWB</a> is implemented, the architecture requires that this field is zero so that no levels of data cache need to be cleaned in order to manage coherency with instruction fetches.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_clidr_fieldset_0_loc">LoC, bits \[26:24\]</span>  
Level of Coherence for the cache hierarchy.

For a description of the values of this field, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state?lang=en#beijgaia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state?lang=en#beijgaia">Terminology for Clean, Invalidate, and Clean and Invalidate instructions</a>.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_clidr_fieldset_0_louis">LoUIS, bits \[23:21\]</span>  
Level of Unification Inner Shareable for the cache hierarchy.

For a description of the values of this field, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state?lang=en#beijgaia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-6-About-cache-maintenance-in-AArch32-state?lang=en#beijgaia">Terminology for Clean, Invalidate, and Clean and Invalidate instructions</a>.

> #### Note
>
> This field does not describe the requirements for instruction cache invalidation. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-37-CTR--Cache-Type-Register?lang=en#reg_aarch32_ctr">CTR</a>.DIC.

> #### Note
>
> When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb">FEAT_S2FWB</a> is implemented, the architecture requires that this field is zero so that no levels of data cache need to be cleaned in order to manage coherency with instruction fetches.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_clidr_fieldset_0_ctypen">Ctype\<n\>, bits \[3(n-1)+2:3(n-1)\], for n = 7 to 1</span>  
Cache Type fields. Indicate the type of cache that is implemented and can be managed using the architected cache maintenance instructions that operate by set/way at each level, from Level 1 up to a maximum of seven levels of cache hierarchy.

| **Ctype\<n\>** | **Meaning**                           |
|----------------|---------------------------------------|
| `'000'`        | No cache.                             |
| `'001'`        | Instruction cache only.               |
| `'010'`        | Data cache only.                      |
| `'011'`        | Separate instruction and data caches. |
| `'100'`        | Unified cache.                        |

All other values are reserved.

If software reads the Cache Type fields from Ctype1 upwards, once it has seen a value of `'000'`, no caches that can be managed using the architected cache maintenance instructions that operate by set/way exist at further-out levels of the hierarchy. So, for example, if Ctype3 is the first Cache Type field with a value of `'000'`, the values of Ctype4 to Ctype7 must be ignored.

###### Accessing CLIDR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'001'`  | `'0000'` | `'0000'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID2 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR2().TID4 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadCLIDR();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadCLIDR();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadCLIDR();
    end;
