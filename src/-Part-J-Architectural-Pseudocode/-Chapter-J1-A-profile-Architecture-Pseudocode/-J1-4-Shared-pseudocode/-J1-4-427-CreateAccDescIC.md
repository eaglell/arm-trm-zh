##### ​J1.4.427 CreateAccDescIC

##### J1.4.427 CreateAccDescIC

<div>

    // CreateAccDescIC()
    // =================
    // Access descriptor for instruction cache operations
    func CreateAccDescIC(cache : CacheRecord) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_IC);
        accdesc.cacheop         = cache.cacheop;
        accdesc.cachetype       = cache.cachetype;
        accdesc.opscope         = cache.opscope;
        return accdesc;
    end;

</div>
