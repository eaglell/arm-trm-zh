##### ​C5.3.10
DC CIGDPAPA, Clean and Invalidate of Data and Allocation Tags by
PA to PoPA

##### C5.3.10 DC CIGDPAPA, Clean and Invalidate of Data and Allocation Tags by PA to PoPA

The DC CIGDPAPA characteristics are:

Purpose  
Clean and Invalidate data and Allocation Tags in data cache by physical address to the Point of Physical Aliasing.

> #### Note
>
> This instruction cleans and invalidates all copies of the Location specified in the Xt argument, irrespective of any MECID associated with the Location. Memory accesses resulting from the Clean operation use the MECID associated with the cache entry.

<!-- -->

Configuration  
This instruction is present only when FEAT_RME is implemented, FEAT_MTE2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to DC CIGDPAPA are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DC CIGDPAPA is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_dc_cigdpapa_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ee7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ee7" />

</div>

<span id="fieldset_aarch64_dc_cigdpapa_fieldset_0_ns">NS, bit \[63\]</span>  
<span id="field_aarch64_dc_cigdpapa_fieldset_0_ns_ns">When FEAT_RME_GDI is implemented:</span>  
Together with the NSE2 and NSE field, this field specifies the target physical address space.

| NSE2  | NSE   | NS    | Meaning                                                    |
|-------|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'0'` | `'1'` | Non-secure.                                                |
| `'0'` | `'1'` | `'0'` | Root.                                                      |
| `'0'` | `'1'` | `'1'` | Realm.                                                     |
| `'1'` | `'0'` | `'0'` | System Agent.                                              |
| `'1'` | `'0'` | `'1'` | NS Protected.                                              |
| `'1'` | `'1'` | `'0'` | Reserved.                                                  |
| `'1'` | `'1'` | `'1'` | Reserved.                                                  |

If {NSE2, NSE, NS} is reserved, then no cache entries are required to be cleaned or invalidated.

<span id="field_AArch64_DC_CIGDPAPA_fieldset_0_NS_NS">Otherwise:</span>  
Together with the NSE field, this field specifies the target physical address space.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

<!-- -->

<span id="field_aarch64_dc_cigdpapa_fieldset_0_nse">NSE, bit \[62\]</span>  
If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi">FEAT_RME_GDI</a> is implemented, this field together with the NS and NSE2 fields, specifies the target physical address space.

Otherwise, this field and the NS field specify the physical address space

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see DC CIGDPAPA.NS.

<!-- -->

<span id="fieldset_aarch64_dc_cigdpapa_fieldset_0_nse2">NSE2, bit \[61\]</span>  
<span id="field_aarch64_dc_cigdpapa_fieldset_0_nse2_nse2">When FEAT_RME_GDI is implemented:</span>  
Together with the NS and NSE field, this field specifies the target physical address space.

For a description of the values derived by evaluating NS and NSE together, see DC CIGDPAPA.NS.

<span id="field_aarch64_dc_cigdpapa_fieldset_0_nse2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dc_cigdpapa_fieldset_0_reserved">Bits \[60:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_dc_cigdpapa_fieldset_0_pa55_52">PA\[55:52\], bits \[55:52\]</span>  
<span id="field_aarch64_dc_cigdpapa_fieldset_0_pa55_52_pa55_52">When FEAT_D128 is implemented:</span>  
Extension to PA\[51:0\] if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange = 0111. For more information see PA\[51:0\].

<span id="field_aarch64_dc_cigdpapa_fieldset_0_pa55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dc_cigdpapa_fieldset_0_pa">PA, bits \[51:0\]</span>  
Physical address to use. No alignment restrictions apply to this PA.

###### Executing DC CIGDPAPA

- This instruction is not subject to any translation, permission checks, or granule protection checks.

- This instruction affects all caches in the Outer Shareable shareability domain.

- This instruction has the same ordering, observability, and completion behavior as VA-based cache maintenance instructions issued to the Outer Shareable shareability domain.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `DC CIGDPAPA, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'0111'` | `'1110'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_MTE2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoPA);
    end;
