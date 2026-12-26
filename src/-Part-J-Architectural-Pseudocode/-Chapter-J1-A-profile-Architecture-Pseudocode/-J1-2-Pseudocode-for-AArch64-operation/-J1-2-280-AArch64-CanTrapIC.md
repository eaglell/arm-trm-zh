##### ​J1.2.280 AArch64_CanTrapIC

##### J1.2.280 AArch64_CanTrapIC

<div>

    // AArch64_CanTrapIC()
    // ===================
    // Determines whether the execution of the IC instruction can be trapped.
    func AArch64_CanTrapIC(cachetype : CacheType, cacheop : CacheOp, opscope : CacheOpScope) => boolean
    begin
        return (!AArch64_TreatICAsNOP(cachetype, cacheop, opscope) || ImpDefBool(
                “When IC is treated as NOP, instruction cache maintenance operations are trapped”));
    end;

</div>
