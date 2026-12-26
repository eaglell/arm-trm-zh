##### ​J1.2.222 UpdateCacheRecordPoE

##### J1.2.222 UpdateCacheRecordPoE

<div>

    // UpdateCacheRecordPoE()
    // ======================
    // Update the supplied cache record for a DC operation by physical address to PoE.
    func UpdateCacheRecordPoE(regval : bits(64), cache_in : CacheRecord) => CacheRecord
    begin
        var cache : CacheRecord = cache_in;
        cache.shareability      = Shareability_OSH;
        cache.paddress.address  = regval[NUM_PABITS-1:0];
        let ns : bit   = regval[63];
        let nse : bit  = regval[62];
        let nse2 : bit = if IsFeatureImplemented(FEAT_RME_GDI) then regval[61] else ‘0’;
        cache.paddress.paspace = DecodePASpace(nse2, nse, ns);
        cache.cpas = CPASAtPAS(cache.paddress.paspace);
        return cache;
    end;

</div>
