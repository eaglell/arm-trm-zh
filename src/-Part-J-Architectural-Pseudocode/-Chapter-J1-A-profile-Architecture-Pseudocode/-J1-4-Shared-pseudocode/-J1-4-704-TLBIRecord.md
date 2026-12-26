##### ​J1.4.704 TLBIRecord

##### J1.4.704 TLBIRecord

<div>

    // TLBIRecord
    // ==========
    // Details related to a TLBI operation.
    type TLBIRecord of record {
        op : TLBIOp,
        from_aarch64 : boolean, // originated as an AArch64 operation
        security : SecurityState,
        regime : Regime,
        use_vmid : boolean,
        vmid : bits(MAX_VMIDBITS),
        asid : bits(MAX_ASIDBITS),
        level : TLBILevel,
        attr : TLBIMemAttr,
        ipaspace : PASpace,     // For operations that take IPA as input address
        address : bits(64),     // input address, for range operations, start address
        end_address : bits(64), // for range operations, end; address
        d64 : boolean,          // For operations that evict VMSAv8-64 based TLB entries
        d128 : boolean,         // For operations that evict VMSAv9-128 based TLB entries
        ttl : bits(4),          // translation table walk level holding the leaf entry
                                // for the address being invalidated
                                // For Non-Range Invalidations:
                                //   When the ttl is
                                //     ‘00xx’    : this applies to all TLB entries
                                //     Otherwise : TLBIP instructions invalidates D128 TLB
                                //                 entries only
                                //                 TLBI instructions invalidates D64 TLB
                                //                 entries only
                                // For Range Invalidations:
                                //   When the ttl is
                                //     ‘00’      : this applies to all TLB entries
                                //     Otherwise : TLBIP instructions invalidates D128 TLB
                                //                 entries only
                                //                 TLBI instructions invalidates D64 TLB
                                //                 entries only
        tg : bits(2)            // for range operations, translation granule
    };

</div>
