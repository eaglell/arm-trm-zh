##### ​J1.2.218 AArch64_DCTranslate

##### J1.2.218 AArch64_DCTranslate

<div>

    // AArch64_DCTranslate()
    // =====================
    // Translate a DC operation by VA and update the supplied cache record.
    func AArch64_DCTranslate(regval : bits(64), cache_in : CacheRecord,
                             size : integer) => (FaultRecord, CacheRecord)
    begin
        var cache : CacheRecord = cache_in;
        var vaddress : bits(64) = regval;
        if cache.cacheop == CacheOp_Invalidate then
            vaddress = AlignDownSize{64}(regval, size as AddressSize);
        end;
        let aligned : boolean = TRUE;
        let accdesc : AccessDescriptor = CreateAccDescDC(cache);
        let memaddrdesc : AddressDescriptor = AArch64_TranslateAddress(vaddress, accdesc,
                                                                       aligned, size);
        if !IsFault(memaddrdesc) then
            cache.vaddress = vaddress;
            cache.paddress = memaddrdesc.paddress;
            cache.cpas     = CPASAtPAS(memaddrdesc.paddress.paspace);
            if cache.opscope IN {
                               CacheOpScope_PoPS,
                               CacheOpScope_PoDP,
                               CacheOpScope_PoP,
                               CacheOpScope_PoC,
                               CacheOpScope_PoU
                            } then
                cache.shareability = memaddrdesc.memattrs.shareability;
            else
                cache.shareability = Shareability_NSH;
            end;
        end;
        return (memaddrdesc.fault, cache);
    end;

</div>
