##### ​J1.4.468 MemAttrHints

##### J1.4.468 MemAttrHints

<div>

    // MemAttrHints
    // ============
    // Attributes and hints for Normal memory.
    type MemAttrHints of record {
        attrs : bits(2),  // See MemAttr_*, Cacheability attributes
        hints : bits(2),  // See MemHint_*, Allocation hints
        transient : boolean
    };

</div>
