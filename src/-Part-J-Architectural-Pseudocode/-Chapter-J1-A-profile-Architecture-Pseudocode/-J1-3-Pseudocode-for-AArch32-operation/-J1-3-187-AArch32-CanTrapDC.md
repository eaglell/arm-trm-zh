##### ​J1.3.187 AArch32_CanTrapDC

##### J1.3.187 AArch32_CanTrapDC

<div>

    // AArch32_CanTrapDC()
    // ===================
    // Determines whether the execution of the DC instruction can be trapped.
    func AArch32_CanTrapDC(cacheop : CacheOp, opscope : CacheOpScope) => boolean
    begin
        return (!AArch32_TreatDCAsNOP(cacheop, opscope) || ImpDefBool(
                “When DC is treated as NOP, data cache maintenance operations are trapped”));
    end;

</div>
