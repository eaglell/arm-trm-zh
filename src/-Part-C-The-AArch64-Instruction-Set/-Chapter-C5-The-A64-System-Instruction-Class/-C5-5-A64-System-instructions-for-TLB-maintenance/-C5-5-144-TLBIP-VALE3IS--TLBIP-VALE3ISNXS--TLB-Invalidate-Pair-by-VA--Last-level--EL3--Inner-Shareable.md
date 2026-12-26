##### ​C5.5.144
TLBIP VALE3IS, TLBIP VALE3ISNXS, TLB Invalidate Pair by VA, Last
level, EL3, Inner Shareable

##### C5.5.144 TLBIP VALE3IS, TLBIP VALE3ISNXS, TLB Invalidate Pair by VA, Last level, EL3, Inner Shareable

The TLBIP VALE3IS, TLBIP VALE3ISNXS characteristics are:

Purpose  
If EL3 is implemented, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:

  - A 128-bit stage 1 translation table entry, from the final level of the translation table walk, and one of the following applies:

    - TTL64 is 0.

    - TTL64 is 1 and TTL\[3:2\] is `'00'` or treated as `'00'`.

  - A 64-bit stage 1 translation table entry, from the final level of the translation table walk, and one of the following applies:

    - TTL64 is 0 and TTL\[3:2\] is `'00'` or treated as `'00'`.

    - TTL64 is 1.

- The entry would be required to translate the specified VA using the EL3 translation regime.

The invalidation applies to all PEs in the same Inner Shareable shareability domain as the PE that executes this System instruction.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, the nXS variant of this System instruction is defined.

It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

<!-- -->

Configuration  
This instruction is present only when FEAT_D128 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIP VALE3IS, TLBIP VALE3ISNXS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBIP VALE3IS, TLBIP VALE3ISNXS is a 128-bit System instruction.

###### Field descriptions

<div id="aarch64_tlbip_vale3is_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6a8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6a8" />

</div>

<span id="field_aarch64_tlbip_vale3is_fieldset_0_reserved">Bits \[127:108\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbip_vale3is_fieldset_0_va55_12">VA\[55:12\], bits \[107:64\]</span>  
Bits\[55:12\] of the virtual address to match. Any appropriate TLB entries that match the ASID value (if appropriate) and VA will be affected by this System instruction.

The treatment of the low-order bits of this field depends on the translation granule size, as follows:

- Where a 4KB translation granule is being used, all bits are valid and used for the invalidation.

- Where a 16KB translation granule is being used, bits \[1:0\] of this field are <span class="small">RES0</span> and ignored when the instruction is executed, because VA\[13:12\] have no effect on the operation of the instruction.

- Where a 64KB translation granule is being used, bits \[3:0\] of this field are <span class="small">RES0</span> and ignored when the instruction is executed, because VA\[15:12\] have no effect on the operation of the instruction.

<!-- -->

<span id="field_AArch64_TLBIP_VALE3IS_fieldset_0_Reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbip_vale3is_fieldset_0_ttl">TTL, bits \[47:44\]</span>  
<span id="field_aarch64_tlbip_vale3is_fieldset_0_ttl_ttl">When FEAT_TTL is implemented:</span>  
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
<p><code>'00'</code> : Level 0.</p>
<p><code>'01'</code> : Level 1.</p>
<p><code>'10'</code> : Level 2.</p>
<p><code>'11'</code> : Level 3.</p></td>
</tr>
<tr class="odd">
<td><p><code>'10xx'</code></p></td>
<td><p>The entry comes from a 16KB translation granule. The level of walk for the leaf level <code>'xx'</code> is encoded as:</p>
<p><code>'00'</code> : Reserved. Treat as if TTL&lt;3:2&gt; is <code>'00'</code>.</p>
<p><code>'01'</code> : Level 1.</p>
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

<span id="field_aarch64_tlbip_vale3is_fieldset_0_ttl_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[43:33\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tlbip_vale3is_fieldset_0_ttl64">TTL64, bit \[32\]</span>  
<span id="field_aarch64_tlbip_vale3is_fieldset_0_ttl64_ttl64">When FEAT_TLBID is implemented:</span>  
Specifies that the TTL hint applies to VMSAv8-64 TLB entries.

| **TTL64** | **Meaning**                                                                     |
|-----------|---------------------------------------------------------------------------------|
| `'0'`     | The TTL field applies to cached copies of VMSAv9-128 translation table entries. |
| `'1'`     | The TTL field applies to cached copies of VMSAv8-64 translation table entries.  |

<span id="field_aarch64_tlbip_vale3is_fieldset_0_ttl64_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[31:0\]  
Reserved, <span class="small">RES0</span>.

###### Executing TLBIP VALE3IS, TLBIP VALE3ISNXS

This system instruction is an alias of the SYSP instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBIP VALE3IS{, <Xt>, <Xt2>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1000'` | `'0011'` | `'101'` |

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
            AArch64_TLBIP_VA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_ISH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
        end;
    end;

###### `TLBIP VALE3ISNXS{, <Xt>, <Xt2>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1001'` | `'0011'` | `'101'` |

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
            AArch64_TLBIP_VA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_ISH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
        end;
    end;
