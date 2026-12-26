##### ​J1.4.789 IsTaggableMemAttr

##### J1.4.789 IsTaggableMemAttr

<div>

    // IsTaggableMemAttr()
    // ===================
    // Determine whether the current memory attributes support MTE
    pure func IsTaggableMemAttr(attrs : MemoryAttributes) => boolean
    begin
        return ((attrs.memtype == MemType_Normal)  &&
                (attrs.inner.attrs == MemAttr_WB)  &&
                (attrs.inner.hints == MemHint_RWA) &&
                (!attrs.inner.transient)           &&
                (attrs.outer.attrs == MemAttr_WB)  &&
                (attrs.outer.hints == MemHint_RWA) &&
                (!attrs.outer.transient));
    end;

</div>
