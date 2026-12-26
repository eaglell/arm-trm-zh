##### ​J1.4.417 CreateAccDescDC

##### J1.4.417 CreateAccDescDC

<div>

    // CreateAccDescDC()
    // =================
    // Access descriptor for data cache operations
    func CreateAccDescDC(cache : CacheRecord) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_DC);
        accdesc.cacheop         = cache.cacheop;
        accdesc.cachetype       = cache.cachetype;
        accdesc.opscope         = cache.opscope;
        return accdesc;
    end;

</div>
