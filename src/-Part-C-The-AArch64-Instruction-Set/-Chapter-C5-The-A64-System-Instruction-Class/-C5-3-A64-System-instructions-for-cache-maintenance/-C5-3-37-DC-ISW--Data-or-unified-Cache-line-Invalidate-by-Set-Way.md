##### ​C5.3.37
DC ISW, Data or unified Cache line Invalidate by Set/Way

##### C5.3.37 DC ISW, Data or unified Cache line Invalidate by Set/Way

The DC ISW characteristics are:

Purpose  
Invalidate data cache by set/way.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, this instruction might invalidate Allocation Tags from caches. When it invalidates Allocation Tags from caches, it also cleans them.

<!-- -->

Configuration  
AArch64 System instruction DC ISW performs the same function as AArch32 System instruction <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw">DCISW</a>.

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DC ISW are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DC ISW is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_dc_isw_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a2f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a2f" />

</div>

<span id="field_aarch64_dc_isw_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dc_isw_fieldset_0_setway">SetWay, bits \[31:4\]</span>  
Contains two fields:

- Way, bits\[31:32-A\], the number of the way to operate on.
- Set, bits\[B-1:L\], the number of the set to operate on.

Bits\[L-1:4\] are <span class="small">RES0</span>.

A = Log<sub>2</sub>(ASSOCIATIVITY), L = Log<sub>2</sub>(LINELEN), B = (L + S), S = Log<sub>2</sub>(NSETS).

ASSOCIATIVITY, LINELEN (line length, in bytes), and NSETS (number of sets) have their usual meanings and are the values for the cache level being operated on. The values of A and S are rounded up to the next integer.

<!-- -->

<span id="field_aarch64_dc_isw_fieldset_0_level">Level, bits \[3:1\]</span>  
Cache level to operate on, minus 1. For example, this field is 0 for operations on L1 cache, or 1 for operations on L2 cache.

<!-- -->

<span id="field_AArch64_DC_ISW_fieldset_0_Reserved">Bit \[0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Executing DC ISW

If this instruction is executed with a set, way or level argument that is larger than the value supported by the implementation then the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> and one of the following occurs:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction performs cache maintenance on one of:

  - No cache lines.

  - A single arbitrary cache line.

  - Multiple arbitrary cache lines.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `DC ISW, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'000'` | `'0111'` | `'0110'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TSW == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DCISW == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_DC(X{64}(t), CacheType_Data, CacheOp_Invalidate, CacheOpScope_SetWay);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_DC(X{64}(t), CacheType_Data, CacheOp_Invalidate, CacheOpScope_SetWay);
    elsif PSTATE.EL == EL3 then
        AArch64_DC(X{64}(t), CacheType_Data, CacheOp_Invalidate, CacheOpScope_SetWay);
    end;
