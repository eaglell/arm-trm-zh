##### ​C5.3.20
DC CISW, Data or unified Cache line Clean and Invalidate by
Set/Way

##### C5.3.20 DC CISW, Data or unified Cache line Clean and Invalidate by Set/Way

The DC CISW characteristics are:

Purpose  
Clean and Invalidate data cache by set/way.

<!-- -->

Configuration  
AArch64 System instruction DC CISW performs the same function as AArch32 System instruction <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-40-DCCISW--Data-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch32_dccisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-40-DCCISW--Data-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch32_dccisw">DCCISW</a>.

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DC CISW are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DC CISW is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_dc_cisw_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bff?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bff" />

</div>

<span id="field_aarch64_dc_cisw_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dc_cisw_fieldset_0_setway">SetWay, bits \[31:4\]</span>  
Contains two fields:

- Way, bits\[31:32-A\], the number of the way to operate on.
- Set, bits\[B-1:L\], the number of the set to operate on.

Bits\[L-1:4\] are <span class="small">RES0</span>.

A = Log<sub>2</sub>(ASSOCIATIVITY), L = Log<sub>2</sub>(LINELEN), B = (L + S), S = Log<sub>2</sub>(NSETS).

ASSOCIATIVITY, LINELEN (line length, in bytes), and NSETS (number of sets) have their usual meanings and are the values for the cache level being operated on. The values of A and S are rounded up to the next integer.

<!-- -->

<span id="field_aarch64_dc_cisw_fieldset_0_level">Level, bits \[3:1\]</span>  
Cache level to operate on, minus 1. For example, this field is 0 for operations on L1 cache, or 1 for operations on L2 cache.

<!-- -->

<span id="field_AArch64_DC_CISW_fieldset_0_Reserved">Bit \[0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Executing DC CISW

If this instruction is executed with a set, way or level argument that is larger than the value supported by the implementation then the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> and one of the following occurs:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction performs cache maintenance on one of:

  - No cache lines.

  - A single arbitrary cache line.

  - Multiple arbitrary cache lines.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `DC CISW, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'000'` | `'0111'` | `'1110'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TSW == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DCCISW == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_DC(X{64}(t), CacheType_Data, CacheOp_CleanInvalidate, CacheOpScope_SetWay);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_DC(X{64}(t), CacheType_Data, CacheOp_CleanInvalidate, CacheOpScope_SetWay);
    elsif PSTATE.EL == EL3 then
        AArch64_DC(X{64}(t), CacheType_Data, CacheOp_CleanInvalidate, CacheOpScope_SetWay);
    end;
