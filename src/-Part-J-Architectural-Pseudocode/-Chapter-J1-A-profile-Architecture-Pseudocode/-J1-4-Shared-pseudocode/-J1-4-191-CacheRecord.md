##### ​J1.4.191 CacheRecord

##### J1.4.191 CacheRecord

<div>

    // CacheRecord
    // ===========
    // Details related to a cache operation.
    type CacheRecord of record {
        acctype       : AccessType,        // Access type
        cacheop       : CacheOp,           // Cache operation
        opscope       : CacheOpScope,      // Cache operation type
        cachetype     : CacheType,         // Cache type
        regval        : bits(64),
        paddress      : FullAddress,
        vaddress      : bits(64),          // For VA operations
        setnum        : integer,           // For SW operations
        waynum        : integer,           // For SW operations
        level         : integer,           // For SW operations
        shareability  : Shareability,
        is_vmid_valid : boolean,           // is vmid valid for current context
        vmid          : bits(MAX_VMIDBITS),
        is_asid_valid : boolean,           // is asid valid for current context
        asid          : bits(MAX_ASIDBITS),
        security      : SecurityState,
        // For inner shareable IC operations, the TLBI Domains the operation is broadcast to
        domains : bits(16),
        // For cache operations to full cache or by setnum/waynum
        // For operations by address, PA space in paddress
        cpas : CachePASpace
    };

</div>
