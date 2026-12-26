##### ​J1.2.738 AArch64_TranslateAddress

##### J1.2.738 AArch64_TranslateAddress

<div>

    // AArch64_TranslateAddress()
    // ==========================
    // Main entry point for translating an address
    func AArch64_TranslateAddress(va : bits(64), accdesc : AccessDescriptor,
                                  aligned : boolean, size : integer) => AddressDescriptor
    begin
        assert size == 0 || va[55] == (va + (size - 1))[55];
        if (SPESampleInFlight &&
            !(accdesc.acctype IN {AccessType_IFETCH, AccessType_SPE, AccessType_TRBE})) then
            SPEStartCounter(SPECounterPosTranslationLatency);
        end;
        var result : AddressDescriptor = AArch64_FullTranslate(va, size, accdesc, aligned);
        if (!IsFault(result) && accdesc.acctype != AccessType_IFETCH &&
              !ImpDefBool(
                  “GPF, GPC, Data SyncExternal Aborts, TagChecks prioritized over Watchpoints”)) then
            result.fault = AArch64_CheckDebug(va, accdesc, size);
        end;
        if (IsFeatureImplemented(FEAT_RME) && !IsFault(result) &&
              IsGranuleProtectionCheckedAccess(accdesc)) then
            result.fault.gpcf = GranuleProtectionCheck(result, accdesc);
            if result.fault.gpcf.gpf != GPCF_None then
                result.fault.statuscode = Fault_GPCFOnOutput;
                result.fault.paddress   = result.paddress;
                result.fault.vaddress   = result.vaddress;
            end;
        end;
        if (!IsFault(result) && accdesc.acctype == AccessType_IFETCH &&
              !ImpDefBool(“Instruction SyncExternal Aborts prioritized over Breakpoints”)) then
            result.fault = AArch64_CheckDebug(va, accdesc, size);
        end;
        if (SPESampleInFlight &&
             !(accdesc.acctype IN {AccessType_IFETCH, AccessType_TRBE, AccessType_SPE})) then
            SPEStopCounter(SPECounterPosTranslationLatency);
        end;
        // Update virtual address for abort functions
        result.vaddress = ZeroExtend{64}(va);
        return result;
    end;

</div>
