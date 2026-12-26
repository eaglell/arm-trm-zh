##### ​C5.3.40
DC ZVA, Data Cache Zero by VA

##### C5.3.40 DC ZVA, Data Cache Zero by VA

The DC ZVA characteristics are:

Purpose  
Zero data cache by address. Zeroes a naturally aligned block of N bytes, where the size of N is identified in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-43-DCZID-EL0--Data-Cache-Zero-ID-Register?lang=en#reg_aarch64_dczid_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-43-DCZID-EL0--Data-Cache-Zero-ID-Register?lang=en#reg_aarch64_dczid_el0">DCZID_EL0</a>.

This instruction might have the poison-atomic property for <span class="small">IMPLEMENTATION DEFINED</span> regions of physical memory.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DC ZVA are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DC ZVA is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_dc_zva_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b21d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b21d" />

</div>

<span id="field_aarch64_dc_zva_fieldset_0_va">VA, bits \[63:0\]</span>  
Virtual address to use. There is no alignment restriction on the address within the block of N bytes that is used.

###### Executing DC ZVA

When this instruction is executed, it can generate memory faults or watchpoints which are prioritized in the same way as other memory-related faults or watchpoints. If a synchronous Data Abort fault or a watchpoint is generated, the CM bit in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.ISS field is set to 0.

If the memory region being zeroed is any type of Device memory that does not support unaligned accesses, this instruction generates an Alignment fault which is prioritized in the same way as other Alignment faults that are determined by the memory type.

This instruction applies to Normal memory regardless of cacheability attributes.

This instruction behaves as a set of Stores to each byte within the block being accessed, and so it:

- Generates a Permission fault if the translation system does not permit writes to the locations.

- Requires the same considerations for ordering and the management of coherency as any other store instructions.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `DC ZVA, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0100'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().DZE == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && HCR_EL2().TDZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DCZVA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_MemZero(X{64}(t), CacheType_Data);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().DZE == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_MemZero(X{64}(t), CacheType_Data);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TDZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DCZVA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_MemZero(X{64}(t), CacheType_Data);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_MemZero(X{64}(t), CacheType_Data);
    elsif PSTATE.EL == EL3 then
        AArch64_MemZero(X{64}(t), CacheType_Data);
    end;
