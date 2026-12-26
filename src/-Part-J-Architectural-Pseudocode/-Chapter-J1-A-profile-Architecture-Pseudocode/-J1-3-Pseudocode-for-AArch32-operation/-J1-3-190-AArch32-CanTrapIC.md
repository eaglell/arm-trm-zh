##### ​J1.3.190 AArch32_CanTrapIC

##### J1.3.190 AArch32_CanTrapIC

<div>

    // AArch32_CanTrapIC()
    // ===================
    // Determines whether the execution of the IC instruction can be trapped.
    func AArch32_CanTrapIC(cacheop : CacheOp, opscope : CacheOpScope) => boolean
    begin
        return (!AArch32_TreatICAsNOP(cacheop, opscope) || ImpDefBool(
                “When IC is treated as NOP, instruction cache maintenance operations are trapped”));
    end;

</div>
