##### ​J1.4.702 TLBIMemAttr

##### J1.4.702 TLBIMemAttr

<div>

    // TLBIMemAttr
    // ===========
    // Defines the attributes of the memory operations that must be completed in
    // order to deem the TLBI operation as completed.
    type TLBIMemAttr of enumeration {
        TLBI_AllAttr,         // All TLB entries within the scope of the invalidation
        TLBI_ExcludeXS        // Only TLB entries with XS=0 within the scope of the invalidation
    };

</div>
