##### ​C5.5.17
TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS, TLB Invalidate by
Intermediate Physical Address, Stage 2, Last level, EL1, Inner
Shareable

##### C5.5.17 TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS, TLB Invalidate by Intermediate Physical Address, Stage 2, Last level, EL1, Inner Shareable

The TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS characteristics are:

Purpose  
If EL2 is implemented and enabled in the current Security state, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:

  - A 64-bit stage 2 only translation table entry, from the final level of the translation table walk.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128">FEAT_D128</a> is implemented, a 128-bit stage 2 only translation table entry, from the final level of the translation table walk, if TTL\[3:2\] is `'00'`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, one of the following applies:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {0, 0} and the entry would be required to translate the specified IPA using the Secure EL1&0 translation regime.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {0, 1} and the entry would be required to translate the specified IPA using the Non-secure EL1&0 translation regime.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} is {1, 1} and the entry would be required to translate the specified IPA using the Realm EL1&0 translation regime.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, one of the following applies:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS is 0 and the entry would be required to translate the specified IPA using the Secure EL1&0 translation regime.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS is 1 and the entry would be required to translate the specified IPA using the Non-secure EL1&0 translation regime.

- The entry would be used with the current VMID.

The invalidation is not required to apply to caching structures that combine stage 1 and stage 2 translation table entries.

The invalidation applies to all PEs in the same Inner Shareable shareability domain as the PE that executes this System instruction.

For more information about the architectural requirements for this System instruction, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-7-Operation-of-the-TLB-maintenance-instructions?lang=en#mdsec_invalidating_tlb_entries_from_stage_2_translations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-7-Operation-of-the-TLB-maintenance-instructions?lang=en#mdsec_invalidating_tlb_entries_from_stage_2_translations">‘Invalidating TLB entries from stage 2 translations’</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, the nXS variant of this System instruction is defined.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_tlbi_ipas2le1is_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89831?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89831" />

</div>

<span id="fieldset_aarch64_tlbi_ipas2le1is_fieldset_0_ns">NS, bit \[63\]</span>  
<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ns_ns">When FEAT_RME is implemented:</span>  
When the instruction is executed and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} == {0, 0}, NS selects the IPA space.

| **NS** | **Meaning**                         |
|--------|-------------------------------------|
| `'0'`  | IPA is in the Secure IPA space.     |
| `'1'`  | IPA is in the Non-secure IPA space. |

When the instruction is executed and SCR_EL3.{NSE, NS} == {1, 1}, this field is <span class="small">RES0</span>, and the instruction applies only to the Realm IPA space.

When the instruction is executed and SCR_EL3.{NSE, NS} == {0, 1}, this field is <span class="small">RES0</span>, and the instruction applies only to the Non-secure IPA space.

<span id="field_AArch64_TLBI_IPAS2LE1IS_fieldset_0_NS_NS">When FEAT_SEL2 is implemented and FEAT_RME is not implemented:</span>  
Not Secure. Specifies the IPA space.

| **NS** | **Meaning**                         |
|--------|-------------------------------------|
| `'0'`  | IPA is in the Secure IPA space.     |
| `'1'`  | IPA is in the Non-secure IPA space. |

When the instruction is executed in Non-secure state, this field is <span class="small">RES0</span>, and the instruction applies only to the Non-secure IPA space.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_sel2">FEAT_SEL2</a> is not implemented, or if EL2 is disabled in the current Security state, this field is <span class="small">RES0</span>.

<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_reserved">Bits \[62:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbi_ipas2le1is_fieldset_0_ttl">TTL, bits \[47:44\]</span>  
<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ttl_ttl">When FEAT_TTL is implemented:</span>  
Translation Table Level. Indicates the level of the translation table walk that holds the leaf entry for the address being invalidated.

<table>
<thead>
<tr class="header">
<th><strong>TTL</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00xx'</code></p></td>
<td><p>No information supplied as to the translation table level. Hardware must assume that the entry can be from any level. In this case, TTL&lt;1:0&gt; is <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td><p><code>'01xx'</code></p></td>
<td><p>The entry comes from a 4KB translation granule. The level of walk for the leaf level <code>'xx'</code> is encoded as:</p>
<p><code>'00'</code> : If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, level 0. Otherwise, treat as if TTL&lt;3:2&gt; is <code>'00'</code>.</p>
<p><code>'01'</code> : Level 1.</p>
<p><code>'10'</code> : Level 2.</p>
<p><code>'11'</code> : Level 3.</p></td>
</tr>
<tr class="odd">
<td><p><code>'10xx'</code></p></td>
<td><p>The entry comes from a 16KB translation granule. The level of walk for the leaf level <code>'xx'</code> is encoded as:</p>
<p><code>'00'</code> : Reserved. Treat as if TTL&lt;3:2&gt; is <code>'00'</code>.</p>
<p><code>'01'</code> : If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, level 1. Otherwise, treat as if TTL&lt;3:2&gt; is <code>'00'</code>.</p>
<p><code>'10'</code> : Level 2.</p>
<p><code>'11'</code> : Level 3.</p></td>
</tr>
<tr class="even">
<td><p><code>'11xx'</code></p></td>
<td><p>The entry comes from a 64KB translation granule. The level of walk for the leaf level <code>'xx'</code> is encoded as:</p>
<p><code>'00'</code> : Reserved. Treat as if TTL&lt;3:2&gt; is <code>'00'</code>.</p>
<p><code>'01'</code> : Level 1.</p>
<p><code>'10'</code> : Level 2.</p>
<p><code>'11'</code> : Level 3.</p></td>
</tr>
</tbody>
</table>

If an incorrect value of the TTL field is specified for the entry being invalidated by the instruction, then no entries are required by the architecture to be invalidated from the TLB.

<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ttl_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbi_ipas2le1is_fieldset_0_ipa55_52">IPA\[55:52\], bits \[43:40\]</span>  
<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ipa55_52_ipa55_52">When FEAT_D128 is implemented:</span>  
Extension to IPA\[47:12\]. For more information, see IPA\[47:12\].

<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ipa55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbi_ipas2le1is_fieldset_0_ipa51_48">IPA\[51:48\], bits \[39:36\]</span>  
<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ipa51_48_ipa51_48">When FEAT_LPA is implemented:</span>  
Extension to IPA\[47:12\]. For more information, see IPA\[47:12\].

<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ipa51_48_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbi_ipas2le1is_fieldset_0_ipa47_12">IPA\[47:12\], bits \[35:0\]</span>  
Bits\[47:12\] of the intermediate physical address to match. For implementations with fewer than 48 bits, the upper bits of this field are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange is `'0111'`, bits IPA\[55:48\] form the upper part of the address value.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange is `'0110'`, bits IPA\[51:48\] form the upper part of the address value and bits IPA\[55:52\] are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange is not `'0110'` and not `'0111'`, bits IPA\[55:48\] are <span class="small">RES0</span>.

###### Executing TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBI IPAS2LE1IS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'100'` | `'1000'` | `'0000'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_TLBI_IPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Last, TLBI_AllAttr, X{64}(t));
    elsif PSTATE.EL == EL3 then
        if !EL2Enabled() then
            return;
        else
            if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
                return;
            else
                AArch64_TLBI_IPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Last, TLBI_AllAttr, X{64}(t));
            end;
        end;
    end;

###### `When FEAT_XS is implemented TLBI IPAS2LE1ISNXS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'100'` | `'1001'` | `'0000'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_XS) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_TLBI_IPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Last, TLBI_ExcludeXS, X{64}(t));
    elsif PSTATE.EL == EL3 then
        if !EL2Enabled() then
            return;
        else
            if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
                return;
            else
                AArch64_TLBI_IPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Last, TLBI_ExcludeXS, X{64}(t));
            end;
        end;
    end;
