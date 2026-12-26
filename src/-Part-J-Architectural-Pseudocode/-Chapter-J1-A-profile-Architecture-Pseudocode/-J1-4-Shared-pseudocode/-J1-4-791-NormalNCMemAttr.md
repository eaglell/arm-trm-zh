##### ​J1.4.791 NormalNCMemAttr

##### J1.4.791 NormalNCMemAttr

<div>

    // NormalNCMemAttr()
    // =================
    // Normal Non-cacheable memory attributes
    func NormalNCMemAttr() => MemoryAttributes
    begin
        var non_cacheable : MemAttrHints;
        non_cacheable.attrs = MemAttr_NC;
        var nc_memattrs : MemoryAttributes;
        nc_memattrs.memtype      = MemType_Normal;
        nc_memattrs.outer        = non_cacheable;
        nc_memattrs.inner        = non_cacheable;
        nc_memattrs.shareability = Shareability_OSH;
        nc_memattrs.tags         = MemTag_Untagged;
        nc_memattrs.notagaccess  = FALSE;
        return nc_memattrs;
    end;

</div>
