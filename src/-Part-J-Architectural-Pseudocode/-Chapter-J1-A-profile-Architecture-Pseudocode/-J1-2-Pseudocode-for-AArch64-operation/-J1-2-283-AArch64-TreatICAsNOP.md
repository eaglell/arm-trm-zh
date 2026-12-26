##### ​J1.2.283 AArch64_TreatICAsNOP

##### J1.2.283 AArch64_TreatICAsNOP

<div>

    // AArch64_TreatICAsNOP()
    // ======================
    // Determines whether the execution of the IC instruction is treated as a NOP.
    func AArch64_TreatICAsNOP(cachetype : CacheType, cacheop : CacheOp,
                              opscope : CacheOpScope) => boolean
    begin
        if CTR_EL0().DIC == ‘1’ then
            return ImpDefBool(“IC is treated as NOP”);
        end;
        return FALSE;
    end;

</div>
