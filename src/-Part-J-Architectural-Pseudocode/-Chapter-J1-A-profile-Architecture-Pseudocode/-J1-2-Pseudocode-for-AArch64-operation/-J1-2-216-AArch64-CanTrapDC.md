##### ​J1.2.216 AArch64_CanTrapDC

##### J1.2.216 AArch64_CanTrapDC

<div>

    // AArch64_CanTrapDC()
    // ===================
    // Determines whether the execution of the DC instruction can be trapped.
    func AArch64_CanTrapDC(cachetype : CacheType, cacheop : CacheOp, opscope : CacheOpScope) => boolean
    begin
        return (!AArch64_TreatDCAsNOP(cachetype, cacheop, opscope) || ImpDefBool(
                “When DC is treated as NOP, data cache maintenance operations are trapped”));
    end;

</div>
