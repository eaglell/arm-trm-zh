##### ​G8.2.40
DCCISW, Data Cache line Clean and Invalidate by Set/Way

##### G8.2.40 DCCISW, Data Cache line Clean and Invalidate by Set/Way

The DCCISW characteristics are:

Purpose  
Clean and Invalidate data or unified cache line by set/way.

<!-- -->

Configuration  
AArch32 System instruction DCCISW performs the same function as AArch64 System instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-20-DC-CISW--Data-or-unified-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch64_dc_cisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-20-DC-CISW--Data-or-unified-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch64_dc_cisw">DC CISW</a>.

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DCCISW are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DCCISW is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_dccisw_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab0e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab0e" />

</div>

<span id="field_aarch32_dccisw_fieldset_0_setway">SetWay, bits \[31:4\]</span>  
Contains two fields:

- Way, bits\[31:32-A\], the number of the way to operate on.
- Set, bits\[B-1:L\], the number of the set to operate on.

Bits\[L-1:4\] are <span class="small">RES0</span>.

A = Log<sub>2</sub>(ASSOCIATIVITY), L = Log<sub>2</sub>(LINELEN), B = (L + S), S = Log<sub>2</sub>(NSETS).

ASSOCIATIVITY, LINELEN (line length, in bytes), and NSETS (number of sets) have their usual meanings and are the values for the cache level being operated on. The values of A and S are rounded up to the next integer.

<!-- -->

<span id="field_aarch32_dccisw_fieldset_0_level">Level, bits \[3:1\]</span>  
Cache level to operate on, minus 1. For example, this field is 0 for operations on L1 cache, or 1 for operations on L2 cache.

<!-- -->

<span id="field_aarch32_dccisw_fieldset_0_reserved">Bit \[0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Executing DCCISW

If this instruction is executed with a set, way or level argument that is larger than the value supported by the implementation then the behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> and one of the following occurs:

- The instruction is <span class="small">UNDEFINED</span>
- The instruction performs cache maintenance on one of:
  - No cache lines.
  - A single arbitrary cache line.
  - Multiple arbitrary cache lines.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'1110'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TSW == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TSW == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch32_DC(R(t), CacheOp_CleanInvalidate, CacheOpScope_SetWay);
        end;
    elsif PSTATE.EL == EL2 then
        AArch32_DC(R(t), CacheOp_CleanInvalidate, CacheOpScope_SetWay);
    elsif PSTATE.EL == EL3 then
        AArch32_DC(R(t), CacheOp_CleanInvalidate, CacheOpScope_SetWay);
    end;
