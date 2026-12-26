##### ​J1.3.189 AArch32_TreatDCAsNOP

##### J1.3.189 AArch32_TreatDCAsNOP

<div>

    // AArch32_TreatDCAsNOP()
    // ======================
    // Determines whether the execution of the DC instruction is treated as a NOP.
    func AArch32_TreatDCAsNOP(cacheop : CacheOp, opscope : CacheOpScope) => boolean
    begin
        // DC to PoU: IMPLEMENTATION DEFINED - treated as NOP if LoUU and LoUIS are 0
        if opscope == CacheOpScope_PoU && CLIDR().LoUU == ‘000’ && CLIDR().LoUIS == ‘000’ then
            return ImpDefBool(“DC to PoU is treated as a NOP”);
        end;
        // DC to PoC: IMPLEMENTATION DEFINED - treated as NOP if LoC is 0
        if opscope == CacheOpScope_PoC && CLIDR().LoC == ‘000’ then
            return ImpDefBool(“DC to PoC is treated as a NOP”);
        end;
        return FALSE;
    end;

</div>
