##### ​C5.3.15
DC CIGDVAPS, Clean and Invalidate of Data and Allocation Tags by
VA to PoPS

##### C5.3.15 DC CIGDVAPS, Clean and Invalidate of Data and Allocation Tags by VA to PoPS

The DC CIGDVAPS characteristics are:

Purpose  
Clean and Invalidate data and Allocation Tags in data cache by virtual address to the Point of Physical Storage.

> #### Note
>
> This instruction cleans and invalidates all copies of the Location specified in the Xt argument, irrespective of any MECID associated with the Location. Memory accesses resulting from the Clean operation use the MECID associated with the cache entry.

<!-- -->

Configuration  
This instruction is present only when FEAT_PoPS is implemented, FEAT_MTE2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to DC CIGDVAPS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DC CIGDVAPS is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_dc_cigdvaps_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ffc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ffc" />

</div>

<span id="field_aarch64_dc_cigdvaps_fieldset_0_va">VA, bits \[63:0\]</span>  
Virtual address to use. No alignment restrictions apply to this VA.

###### Executing DC CIGDVAPS

Execution of this instruction might require an address translation from VA to PA, and that translation might fault. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdiihgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-9-A64-Cache-maintenance-instructions?lang=en#chdiihgc">‘The data cache maintenance instruction (DC)’</a>.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `DC CIGDVAPS, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'000'` | `'0111'` | `'1111'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_PoPS) && IsFeatureImplemented(FEAT_MTE2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TPCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGITR2_EL2().nDCCIVAPS == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoPS);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoPS);
    elsif PSTATE.EL == EL3 then
        AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoPS);
    end;
