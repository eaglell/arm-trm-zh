##### ​J1.4.472 MemoryAttributes

##### J1.4.472 MemoryAttributes

<div>

    // MemoryAttributes
    // ================
    // Memory attributes descriptor
    type MemoryAttributes of record {
        memtype : MemType,
        device : DeviceType,         // For Device memory types
        inner : MemAttrHints,        // Inner hints and attributes
        outer : MemAttrHints,        // Outer hints and attributes
        shareability : Shareability, // Shareability attribute
        tags : MemTagType,           // MTE tag type for this memory.
        notagaccess : boolean,       // Allocation Tag access permission
        xs : bit                     // XS attribute
    };

</div>
