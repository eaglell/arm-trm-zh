##### ​J1.2.217 AArch64_DC

##### J1.2.217 AArch64_DC

<div>

    // AArch64_DC()
    // ============
    // Perform Data Cache Operation.
    func AArch64_DC(regval : bits(64), cachetype : CacheType,
                    cacheop : CacheOp, opscope_in : CacheOpScope)
    begin
        var opscope : CacheOpScope = opscope_in;
        var cache : CacheRecord;
        cache.acctype   = AccessType_DC;
        cache.cachetype = cachetype;
        cache.cacheop   = cacheop;
        if opscope != CacheOpScope_SetWay then
            if EL2Enabled() && !IsInHost() && PSTATE.EL IN {EL0, EL1} then
                cache.is_vmid_valid = TRUE;
                cache.vmid          = VMID();
            else
                cache.is_vmid_valid = FALSE;
            end;
            if PSTATE.EL == EL0 then
                cache.is_asid_valid = TRUE;
                cache.asid          = ASID();
            else
                cache.is_asid_valid = FALSE;
            end;
        end;
        if opscope == CacheOpScope_PoPS && !ImpDefBool(“Memory system supports PoPS”) then
            opscope = CacheOpScope_PoC;
        end;
        if opscope == CacheOpScope_PoDP && !ImpDefBool(“Memory system supports PoDP”) then
            opscope = CacheOpScope_PoP;
        end;
        if opscope == CacheOpScope_PoP && !ImpDefBool(“Memory system supports PoP”) then
            opscope = CacheOpScope_PoC;
        end;
        cache.opscope = opscope;
        case opscope of
            when CacheOpScope_SetWay =>
                cache = UpdateCacheRecordSetWay(regval, cache);
            when CacheOpScope_PoE =>
                assert cachetype IN {CacheType_Data, CacheType_Data_Tag};
                cache = UpdateCacheRecordPoE(regval, cache);
                // If {NSE2, NSE, NS} is reserved, then no cache entries are required
                // to be cleaned or invalidated.
                if !(cache.paddress.paspace IN {PAS_Realm, PAS_NonSecureProtected,
                                                PAS_SystemAgent}) then
                    ExecuteAsNOP();
                end;
                if ImpDefBool(“Apply granule protection check on DC to PoE”) then
                    var memaddrdesc : AddressDescriptor;
                    let accdesc : AccessDescriptor = CreateAccDescDC(cache);
                    memaddrdesc.paddress   = cache.paddress;
                    memaddrdesc.fault.gpcf = GranuleProtectionCheck(memaddrdesc, accdesc);
                    if memaddrdesc.fault.gpcf.gpf != GPCF_None then
                        memaddrdesc.fault.statuscode = Fault_GPCFOnOutput;
                        memaddrdesc.fault.paddress   = memaddrdesc.paddress;
                        memaddrdesc.fault.vaddress   = ARBITRARY : bits(64);
                        AArch64_Abort(memaddrdesc.fault);
                    end;
                end;
            when CacheOpScope_PoPA =>
                assert cachetype IN {CacheType_Data, CacheType_Data_Tag};
                cache = UpdateCacheRecordPoPA(regval, cache);
                // If {NSE2, NSE, NS} is reserved, then no cache entries are required
                // to be cleaned or invalidated.
                if (cache.paddress.paspace IN {PAS_NA6, PAS_NA7} ||
                      (cache.paddress.paspace == PAS_Secure && !IsFeatureImplemented(FEAT_Secure))) then
                    ExecuteAsNOP();
                end;
            otherwise =>
                var size : integer = 0;
                if cacheop == CacheOp_Invalidate then
                    size = DataCacheWatchpointSize();
                end;
                var fault : FaultRecord;
                (fault, cache) = AArch64_DCTranslate(regval, cache, size);
                if IsFault(fault.statuscode) then
                    fault.vaddress = regval;
                    AArch64_Abort(fault);
                end;
        end;
        if (cacheop == CacheOp_Invalidate && PSTATE.EL == EL1 && EL2Enabled() &&
              EffectiveHCR_EL2_DC()::HCR_EL2().VM != ‘00’) then
            cache.cacheop = CacheOp_CleanInvalidate;
        end;
        if cache.cpas == CPAS_Secure && !HaveSecureState() then
            ExecuteAsNOP();
        end;
        CACHE_OP(cache);
        return;
    end;

</div>
