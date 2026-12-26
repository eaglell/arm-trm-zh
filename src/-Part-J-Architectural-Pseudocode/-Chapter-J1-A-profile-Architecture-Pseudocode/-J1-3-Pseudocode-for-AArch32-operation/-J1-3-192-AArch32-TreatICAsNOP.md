##### ​J1.3.192 AArch32_TreatICAsNOP

##### J1.3.192 AArch32_TreatICAsNOP

<div>

    // AArch32_TreatICAsNOP()
    // ======================
    // Determines whether the execution of the IC instruction is treated as a NOP.
    func AArch32_TreatICAsNOP(cacheop : CacheOp, opscope : CacheOpScope) => boolean
    begin
        if CTR().DIC == ‘1’ then
            return ImpDefBool(“IC is treated as NOP”);
        end;
        return FALSE;
    end;

</div>
