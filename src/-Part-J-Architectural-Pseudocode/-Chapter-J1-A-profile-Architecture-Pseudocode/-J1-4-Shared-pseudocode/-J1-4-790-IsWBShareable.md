##### ​J1.4.790 IsWBShareable

##### J1.4.790 IsWBShareable

<div>

    // IsWBShareable()
    // ===============
    // Determines whether the given memory attributes are iWBoWB Shareable
    func IsWBShareable(memattrs : MemoryAttributes) => boolean
    begin
        return (memattrs.memtype == MemType_Normal &&
                memattrs.inner.attrs == MemAttr_WB &&
                memattrs.outer.attrs == MemAttr_WB &&
                memattrs.shareability IN {Shareability_ISH, Shareability_OSH});
    end;

</div>
