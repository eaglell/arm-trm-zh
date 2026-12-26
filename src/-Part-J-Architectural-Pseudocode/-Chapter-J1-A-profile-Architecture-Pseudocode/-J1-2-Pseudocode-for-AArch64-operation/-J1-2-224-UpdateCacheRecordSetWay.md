##### ​J1.2.224 UpdateCacheRecordSetWay

##### J1.2.224 UpdateCacheRecordSetWay

<div>

    // UpdateCacheRecordSetWay()
    // =========================
    // Update the supplied cache record for a set and way DC operation.
    func UpdateCacheRecordSetWay(regval : bits(64), cache_in : CacheRecord) => CacheRecord
    begin
        var cache : CacheRecord = cache_in;
        let ss : SecurityState  = SecurityStateAtEL(PSTATE.EL);
        cache.cpas                    = CPASAtSecurityState(ss);
        cache.shareability            = Shareability_NSH;
        cache.(setnum, waynum, level) = DecodeSW(regval, cache.cachetype);
        if (cache.cacheop == CacheOp_Invalidate && PSTATE.EL == EL1 && EL2Enabled() &&
              (HCR_EL2().SWIO == ‘1’ || EffectiveHCR_EL2_DC()::HCR_EL2().VM != ‘00’)) then
            cache.cacheop = CacheOp_CleanInvalidate;
        end;
        return cache;
    end;

</div>
