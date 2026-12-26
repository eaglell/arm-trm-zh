##### ​C5.3.39
DC ZGBVA, Data Cache Zero Allocation tag block by VA

##### C5.3.39 DC ZGBVA, Data Cache Zero Allocation tag block by VA

The DC ZGBVA characteristics are:

Purpose  
Zero Allocation tag block by address. Zeroes a naturally aligned block of N tags, where the size of N is identified in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-43-DCZID-EL0--Data-Cache-Zero-ID-Register?lang=en#reg_aarch64_dczid_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-43-DCZID-EL0--Data-Cache-Zero-ID-Register?lang=en#reg_aarch64_dczid_el0">DCZID_EL0</a>.TBS.

> #### Note
>
> This zeroes tags whether they are in part of a data cache or a separate tag cache.

This instruction might have the poison-atomic property for <span class="small">IMPLEMENTATION DEFINED</span> regions of physical memory.

<!-- -->

Configuration  
This instruction is present only when FEAT_MTETC is implemented. Otherwise, direct accesses to DC ZGBVA are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DC ZGBVA is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_dc_zgbva_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5cd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5cd" />

</div>

<span id="field_aarch64_dc_zgbva_fieldset_0_va">VA, bits \[63:0\]</span>  
Virtual address to use. There is no alignment restriction on the address within the block of N tags that is used.

###### Executing DC ZGBVA

When this instruction is executed, it can generate memory faults or watchpoints which are prioritized in the same way as other memory-related faults or watchpoints. If a synchronous Data Abort fault or a watchpoint is generated, the CM bit in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.ISS field is set to 0.

For a DC ZGBVA instruction executed to any type of Device memory, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether it generates an Alignment Fault determined by the memory type. Allocation tags at the specified addresses are not modified.

This instruction applies to Normal memory regardless of cacheability attributes.

This instruction behaves as a set of Stores to each Allocation tag within the block being accessed, and so it:

- Generates a Permission fault if the translation system does not permit writes to the locations.
- Requires the same considerations for ordering and the management of coherency as any other store to Allocation tag instructions.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `DC ZGBVA, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0100'` | `'101'` |

    if !IsFeatureImplemented(FEAT_MTETC) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().DZE == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && HCR_EL2().TDZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT2) && (!HaveEL(EL3) || SCR_EL3().FGTEn2 == '1') && HFGITR2_EL2().DCGBVA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().DZE == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_MemZero(X{64}(t), CacheType_TagZero);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TDZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && (!HaveEL(EL3) || SCR_EL3().FGTEn2 == '1') && HFGITR2_EL2().DCGBVA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_MemZero(X{64}(t), CacheType_TagZero);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_MemZero(X{64}(t), CacheType_TagZero);
    elsif PSTATE.EL == EL3 then
        AArch64_MemZero(X{64}(t), CacheType_TagZero);
    end;
