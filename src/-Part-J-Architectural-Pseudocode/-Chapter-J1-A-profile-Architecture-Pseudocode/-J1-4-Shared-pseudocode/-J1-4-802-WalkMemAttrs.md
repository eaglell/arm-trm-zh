##### ​J1.4.802 WalkMemAttrs

##### J1.4.802 WalkMemAttrs

<div>

    // WalkMemAttrs()
    // ==============
    // Retrieve memory attributes of translation table walk
    func WalkMemAttrs(sh : bits(2), irgn : bits(2), orgn : bits(2)) => MemoryAttributes
    begin
        var walkmemattrs : MemoryAttributes;
        walkmemattrs.memtype      = MemType_Normal;
        walkmemattrs.shareability = DecodeShareability(sh);
        walkmemattrs.inner        = DecodeSDFAttr(irgn);
        walkmemattrs.outer        = DecodeSDFAttr(orgn);
        walkmemattrs.tags         = MemTag_Untagged;
        if (walkmemattrs.inner.attrs == MemAttr_WB &&
                walkmemattrs.outer.attrs == MemAttr_WB) then
            walkmemattrs.xs = ‘0’;
        else
            walkmemattrs.xs = ‘1’;
        end;
        walkmemattrs.notagaccess = FALSE;
        return walkmemattrs;
    end;

</div>
