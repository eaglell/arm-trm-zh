##### ​C5.5.97 TLBIP RIPAS2LE1OS, TLBIP
RIPAS2LE1OSNXS, TLB Range Invalidate by Intermediate Physical Address,
Stage 2, Last level, EL1, Outer Shareable

##### C5.5.97 TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS, TLB Range Invalidate by Intermediate Physical Address, Stage 2, Last level, EL1, Outer Shareable

The TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS characteristics are:

Purpose  
If EL2 is implemented and enabled in the current Security state, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:

  - A 128-bit stage 2 only translation table entry, from the leaf level of the translation table walk, to the level indicated by the TTL hint, and one of the following applies:

    - TTL64 is 0.

    - TTL64 is 1 and TTL is `'00'` or treated as `'00'`.

  - A 64-bit stage 2 only translation table entry, from the leaf level of the translation table walk, to the level indicated by the TTL hint, and one of the following applies:

    - TTL64 is 0 and TTL is `'00'` or treated as `'00'`.

    - TTL64 is 1.

- The entry is within the address range determined by the formula \[BaseADDR \<= VA \< BaseADDR + ((NUM +1)\*2<sup>(5\*SCALE +1)</sup> \* Translation_Granule_Size)\].

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, one of the following applies:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {0, 0} and the entry would be required to translate any IPA in the specified address range using the Secure EL1&0 translation regime.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {0, 1} and the entry would be required to translate any IPA in the specified address range using the Non-secure EL1&0 translation regime.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {1, 1} and the entry would be required to translate any IPA in the specified address range using the Realm EL1&0 translation regime.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, one of the following applies:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS is 0 and the entry would be required to translate any IPA in the specified address range using the Secure EL1&0 translation regime.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS is 1 and the entry would be required to translate any IPA in the specified address range using the Non-secure EL1&0 translation regime.

- The entry would be used with the current VMID.

The invalidation is not required to apply to caching structures that combine stage 1 and stage 2 translation table entries.

The invalidation applies to all PEs in the same Outer Shareable shareability domain as the PE that executes this System instruction.

If FEAT_TLBID is implemented, the set of PEs is reduced to be PEs that are also within the TLBI Domain specified in the TLBID field and System register configuration.

> #### Note
>
> When a TLB maintenance instruction is generated to the Secure EL1&0 translation regime and is defined to pass a VMID argument, or would be defined to pass a VMID argument if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2==1, then:
>
> - A PE with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2==1 is not architecturally required to invalidate any entries in the Secure EL1&0 translation of a PE in the same required shareability domain with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2==0.
> - A PE with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2==0 is not architecturally required to invalidate any entries in the Secure EL1&0 translation of a PE in the same required shareability domain with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.EEL2==1.
> - A PE is architecturally required to invalidate all relevant entries in the Secure EL1&0 translation of a System MMU in the same required shareability domain with a VMID of 0.

For 128-bit translation table entry, the range of addresses invalidated is <span class="small">UNPREDICTABLE</span> when Block or Page size corresponding to TTL and TG, for the translation system is not aligned.

For more information about the architectural requirements for this System instruction, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-7-Operation-of-the-TLB-maintenance-instructions?lang=en#mdsec_invalidating_tlb_entries_from_stage_2_translations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-7-Operation-of-the-TLB-maintenance-instructions?lang=en#mdsec_invalidating_tlb_entries_from_stage_2_translations">‘Invalidating TLB entries from stage 2 translations’</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, the nXS variant of this System instruction is defined.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

<!-- -->

Configuration  
This instruction is present only when (FEAT_D128 is implemented or FEAT_TLBID is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS is a 128-bit System instruction.

###### Field descriptions

<div id="aarch64_tlbip_ripas2le1os_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a07b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a07b" />

</div>

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_reserved">Bits \[127:108\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_baseaddr55_12">BaseADDR\[55:12\], bits \[107:64\]</span>  
The starting address for the range of the maintenance instructions. This field is BaseADDR\[55:12\] for all translation granules.

<!-- -->

<span id="fieldset_aarch64_tlbip_ripas2le1os_fieldset_0_ns">NS, bit \[63\]</span>  
<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_ns_ns">When FEAT_RME is implemented:</span>  
When the instruction is executed and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} == {0, 0}, NS selects the IPA space.

| **NS** | **Meaning**                         |
|--------|-------------------------------------|
| `'0'`  | IPA is in the Secure IPA space.     |
| `'1'`  | IPA is in the Non-secure IPA space. |

When the instruction is executed and SCR_EL3.{NSE, NS} == {1, 1}, this field is <span class="small">RES0</span>, and the instruction applies only to the Realm IPA space.

When the instruction is executed and SCR_EL3.{NSE, NS} == {0, 1}, this field is <span class="small">RES0</span>, and the instruction applies only to the Non-secure IPA space.

<span id="field_AArch64_TLBIP_RIPAS2LE1OS_fieldset_0_NS_NS">When FEAT_SEL2 is implemented and FEAT_RME is not implemented:</span>  
Not Secure. Specifies the IPA space.

| **NS** | **Meaning**                         |
|--------|-------------------------------------|
| `'0'`  | IPA is in the Secure IPA space.     |
| `'1'`  | IPA is in the Non-secure IPA space. |

When the instruction is executed in Non-secure state, this field is <span class="small">RES0</span>, and the instruction applies only to the Non-secure IPA space.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is not implemented, or if EL2 is disabled in the current Security state, this field is <span class="small">RES0</span>.

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_TLBIP_RIPAS2LE1OS_fieldset_0_Reserved">Bits \[62:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_tg">TG, bits \[47:46\]</span>  
Translation granule size.

| **TG** | **Meaning**              |
|--------|--------------------------|
| `'00'` | Reserved.                |
| `'01'` | 4K translation granule.  |
| `'10'` | 16K translation granule. |
| `'11'` | 64K translation granule. |

The instruction takes a translation granule size for the translations that are being invalidated. If the translations used a different translation granule size than the one being specified, then the architecture does not require that the instruction invalidates any entries.

<!-- -->

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_scale">SCALE, bits \[45:44\]</span>  
The exponent element of the calculation that is used to produce the upper range.

<!-- -->

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_num">NUM, bits \[43:39\]</span>  
The base element of the calculation that is used to produce the upper range.

<!-- -->

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_ttl">TTL, bits \[38:37\]</span>  
TTL Level hint. The TTL hint is only guaranteed to invalidate:

- Non-leaf-level entries in the range up to but not including the level described by the TTL hint.

- Leaf-level entries in the range that match the level described by the TTL hint.

| **TTL** | **Meaning**                                                                        |
|---------|------------------------------------------------------------------------------------|
| `'00'`  | The entries in the range can be using any level for the translation table entries. |
| `'01'`  | The TTL hint indicates level 1.                                                    |
| `'10'`  | The TTL hint indicates level 2.                                                    |
| `'11'`  | The TTL hint indicates level 3.                                                    |

<!-- -->

Bits \[36:33\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbip_ripas2le1os_fieldset_0_ttl64">TTL64, bit \[32\]</span>  
<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_ttl64_ttl64">When FEAT_TLBID is implemented:</span>  
Specifies that the TTL hint applies to VMSAv8-64 TLB entries.

| **TTL64** | **Meaning**                                                                     |
|-----------|---------------------------------------------------------------------------------|
| `'0'`     | The TTL field applies to cached copies of VMSAv9-128 translation table entries. |
| `'1'`     | The TTL field applies to cached copies of VMSAv8-64 translation table entries.  |

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_ttl64_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[31:16\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbip_ripas2le1os_fieldset_0_tlbid">TLBID, bits \[15:0\]</span>  
<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_tlbid_tlbid">When FEAT_TLBID is implemented:</span>  
TLBI Domain.

<span id="field_aarch64_tlbip_ripas2le1os_fieldset_0_tlbid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Executing TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS

This system instruction is an alias of the SYSP instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBIP RIPAS2LE1OS{, <Xt>, <Xt2>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'100'` | `'1000'` | `'0100'` | `'111'` |

    if !((IsFeatureImplemented(FEAT_D128) || IsFeatureImplemented(FEAT_TLBID)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x14);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
    elsif PSTATE.EL == EL3 then
        if !EL2Enabled() then
            return;
        else
            if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
                return;
            else
                AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
            end;
        end;
    end;

###### `TLBIP RIPAS2LE1OSNXS{, <Xt>, <Xt2>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'100'` | `'1001'` | `'0100'` | `'111'` |

    if !((IsFeatureImplemented(FEAT_D128) || IsFeatureImplemented(FEAT_TLBID)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_XS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x14);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
    elsif PSTATE.EL == EL3 then
        if !EL2Enabled() then
            return;
        else
            if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
                return;
            else
                AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
            end;
        end;
    end;
