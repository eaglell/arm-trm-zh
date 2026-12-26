##### ​D24.2.32
CLIDR_EL1, Cache Level ID Register

##### D24.2.32 CLIDR_EL1, Cache Level ID Register

The CLIDR_EL1 characteristics are:

Purpose  
Identifies the type of cache, or caches, that are implemented at each level and can be managed using the architected cache maintenance instructions that operate by set/way or operate on the entire cache at each cache level, up to a maximum of seven levels. Also identifies the Level of Coherence (LoC) and Level of Unification (LoU) for the cache hierarchy.

<!-- -->

Configuration  
AArch64 System register CLIDR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-27-CLIDR--Cache-Level-ID-Register?lang=en#reg_aarch32_clidr">CLIDR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CLIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CLIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_clidr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad21?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad21" />

</div>

<span id="field_aarch64_clidr_el1_fieldset_0_reserved">Bits \[63:47\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_clidr_el1_fieldset_0_ttypen">Ttype\<n\>, bits \[2(n-1)+34:2(n-1)+33\], for n = 7 to 1</span>  
<span id="field_aarch64_clidr_el1_fieldset_0_ttypen_ttypen">When FEAT_MTE2 is implemented:</span>  
Tag cache type. Indicate the type of cache that is implemented and can be managed using the architected cache maintenance instructions that operate by set/way at each level, from Level 1 up to a maximum of seven levels of cache hierarchy.

| **Ttype\<n\>** | **Meaning**                                                                        |
|----------------|------------------------------------------------------------------------------------|
| `'00'`         | No Tag Cache.                                                                      |
| `'01'`         | Separate Allocation Tag Cache.                                                     |
| `'10'`         | Unified Allocation Tag and Data cache, Allocation Tags and Data in unified lines.  |
| `'11'`         | Unified Allocation Tag and Data cache, Allocation Tags and Data in separate lines. |

<span id="field_aarch64_clidr_el1_fieldset_0_ttypen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_clidr_el1_fieldset_0_icb">ICB, bits \[32:30\]</span>  
Inner cache boundary. This field indicates the boundary for caching Inner Cacheable memory regions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ICB** | **Meaning**                                    |
|---------|------------------------------------------------|
| `'000'` | Not disclosed by this mechanism.               |
| `'001'` | L1 cache is the highest Inner Cacheable level. |
| `'010'` | L2 cache is the highest Inner Cacheable level. |
| `'011'` | L3 cache is the highest Inner Cacheable level. |
| `'100'` | L4 cache is the highest Inner Cacheable level. |
| `'101'` | L5 cache is the highest Inner Cacheable level. |
| `'110'` | L6 cache is the highest Inner Cacheable level. |
| `'111'` | L7 cache is the highest Inner Cacheable level. |

Access to this field is RO.

<!-- -->

<span id="field_aarch64_clidr_el1_fieldset_0_louu">LoUU, bits \[29:27\]</span>  
Level of Unification Uniprocessor for the cache hierarchy.

For a description of the values of this field, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#cbhbeggc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#cbhbeggc">Terminology for Clean, Invalidate, and Clean and Invalidate instructions</a>.

> #### Note
>
> This field does not describe the requirements for instruction cache invalidation. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC.

> #### Note
>
> When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb">FEAT_S2FWB</a> is implemented, the architecture requires that this field is zero so that no levels of data cache need to be cleaned in order to manage coherency with instruction fetches.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_clidr_el1_fieldset_0_loc">LoC, bits \[26:24\]</span>  
Level of Coherence for the cache hierarchy.

For a description of the values of this field, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#cbhbeggc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#cbhbeggc">Terminology for Clean, Invalidate, and Clean and Invalidate instructions</a>.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_clidr_el1_fieldset_0_louis">LoUIS, bits \[23:21\]</span>  
Level of Unification Inner Shareable for the cache hierarchy.

For a description of the values of this field, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#cbhbeggc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#cbhbeggc">Terminology for Clean, Invalidate, and Clean and Invalidate instructions</a>.

> #### Note
>
> This field does not describe the requirements for instruction cache invalidation. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC.

> #### Note
>
> When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_s2fwb">FEAT_S2FWB</a> is implemented, the architecture requires that this field is zero so that no levels of data cache need to be cleaned in order to manage coherency with instruction fetches.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_clidr_el1_fieldset_0_ctypen">Ctype\<n\>, bits \[3(n-1)+2:3(n-1)\], for n = 7 to 1</span>  
Cache Type fields. Indicate the type of cache that is implemented and can be managed using the architected cache maintenance instructions that operate by set/way at each level, from Level 1 up to a maximum of seven levels of cache hierarchy. Possible values of each field are:

| **Ctype\<n\>** | **Meaning**                           |
|----------------|---------------------------------------|
| `'000'`        | No cache.                             |
| `'001'`        | Instruction cache only.               |
| `'010'`        | Data cache only.                      |
| `'011'`        | Separate instruction and data caches. |
| `'100'`        | Unified cache.                        |

All other values are reserved.

If software reads the Cache Type fields from Ctype1 upwards, once it has seen a value of `'000'`, no caches that can be managed using the architected cache maintenance instructions that operate by set/way exist at further-out levels of the hierarchy. So, for example, if Ctype3 is the first Cache Type field with a value of `'000'`, the values of Ctype4 to Ctype7 must be ignored.

###### Accessing CLIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CLIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'001'` | `'0000'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID2 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CLIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCLIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCLIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCLIDR_EL1();
    end;
