##### ​C5.5.121
TLBIP RVALE3OS, TLBIP RVALE3OSNXS, TLB Range Invalidate by VA,
Last level, EL3, Outer Shareable

##### C5.5.121 TLBIP RVALE3OS, TLBIP RVALE3OSNXS, TLB Range Invalidate by VA, Last level, EL3, Outer Shareable

The TLBIP RVALE3OS, TLBIP RVALE3OSNXS characteristics are:

Purpose  
If EL3 is implemented, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:

  - A 128-bit stage 1 translation table entry, from final level of the translation table walk, to the level indicated by the TTL hint, and one of the following applies:

    - TTL64 is 0.

    - TTL64 is 1 and TTL is `'00'` or treated as `'00'`.

  - A 64-bit stage 1 translation table entry, from final level of the translation table walk, to the level indicated by the TTL hint, and one of the following applies:

    - TTL64 is 0 and TTL is `'00'` or treated as `'00'`.

    - TTL64 is 1.

- The entry would be required to translate any VA in the specified address range using the EL3 translation regime.

- The entry is within the address range determined by the formula \[BaseADDR \<= VA \< BaseADDR + ((NUM +1)\*2<sup>(5\*SCALE +1)</sup> \* Translation_Granule_Size)\].

The invalidation applies to all PEs in the same Outer Shareable shareability domain as the PE that executes this System instruction.

For 128-bit translation table entry, the range of addresses invalidated is <span class="small">UNPREDICTABLE</span> when Block or Page size corresponding to TTL and TG, for the translation system is not aligned.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, the nXS variant of this System instruction is defined.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

<!-- -->

Configuration  
This instruction is present only when FEAT_D128 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIP RVALE3OS, TLBIP RVALE3OSNXS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBIP RVALE3OS, TLBIP RVALE3OSNXS is a 128-bit System instruction.

###### Field descriptions

<div id="aarch64_tlbip_rvale3os_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a379?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a379" />

</div>

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_reserved">Bits \[127:108\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_baseaddr55_12">BaseADDR\[55:12\], bits \[107:64\]</span>  
The starting address for the range of the maintenance instructions. This field is BaseADDR\[55:12\] for all translation granules.

<!-- -->

<span id="field_AArch64_TLBIP_RVALE3OS_fieldset_0_Reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_tg">TG, bits \[47:46\]</span>  
Translation granule size.

| **TG** | **Meaning**              |
|--------|--------------------------|
| `'00'` | Reserved.                |
| `'01'` | 4K translation granule.  |
| `'10'` | 16K translation granule. |
| `'11'` | 64K translation granule. |

The instruction takes a translation granule size for the translations that are being invalidated. If the translations used a different translation granule size than the one being specified, then the architecture does not require that the instruction invalidates any entries.

<!-- -->

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_scale">SCALE, bits \[45:44\]</span>  
The exponent element of the calculation that is used to produce the upper range.

<!-- -->

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_num">NUM, bits \[43:39\]</span>  
The base element of the calculation that is used to produce the upper range.

<!-- -->

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_ttl">TTL, bits \[38:37\]</span>  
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

<span id="fieldset_aarch64_tlbip_rvale3os_fieldset_0_ttl64">TTL64, bit \[32\]</span>  
<span id="field_aarch64_tlbip_rvale3os_fieldset_0_ttl64_ttl64">When FEAT_TLBID is implemented:</span>  
Specifies that the TTL hint applies to VMSAv8-64 TLB entries.

| **TTL64** | **Meaning**                                                                     |
|-----------|---------------------------------------------------------------------------------|
| `'0'`     | The TTL field applies to cached copies of VMSAv9-128 translation table entries. |
| `'1'`     | The TTL field applies to cached copies of VMSAv8-64 translation table entries.  |

<span id="field_aarch64_tlbip_rvale3os_fieldset_0_ttl64_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[31:0\]  
Reserved, <span class="small">RES0</span>.

###### Executing TLBIP RVALE3OS, TLBIP RVALE3OSNXS

This system instruction is an alias of the SYSP instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBIP RVALE3OS{, <Xt>, <Xt2>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1000'` | `'0101'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_D128) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL3) then
            return;
        else
            AArch64_TLBIP_RVA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_OSH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
        end;
    end;

###### `TLBIP RVALE3OSNXS{, <Xt>, <Xt2>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1001'` | `'0101'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_D128) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_XS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL3) then
            return;
        else
            AArch64_TLBIP_RVA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_OSH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
        end;
    end;
