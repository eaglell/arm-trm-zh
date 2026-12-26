##### ​J1.3.236 AArch32_TranslateAddress

##### J1.3.236 AArch32_TranslateAddress

<div>

    // AArch32_TranslateAddress()
    // ==========================
    // Main entry point for translating an address
    func AArch32_TranslateAddress(va : bits(32), accdesc : AccessDescriptor,
                                  aligned : boolean, size : integer) => AddressDescriptor
    begin
        let regime : Regime = TranslationRegime(PSTATE.EL);
        if !RegimeUsingAArch32(regime) then
            return AArch64_TranslateAddress(ZeroExtend{64}(va), accdesc, aligned, size);
        end;
        var result : AddressDescriptor = AArch32_FullTranslate(va, accdesc, aligned);
        if !IsFault(result) && accdesc.acctype != AccessType_IFETCH then
            // For an instruction fetch, CheckDebug will be called
            // after the instruction is read from memory
            result.fault = AArch32_CheckDebug(va, accdesc, size);
        end;
        // Update virtual address for abort functions
        result.vaddress = ZeroExtend{64}(va);
        return result;
    end;

</div>
