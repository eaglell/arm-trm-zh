##### ​J1.4.824 GPTEntry

##### J1.4.824 GPTEntry

<div>

    // GPTEntry
    // ========
    type GPTEntry of record {
        gpi         : bits(4),         // GPI value for this region
        size        : AddressSize,     // Region size
        contig_size : AddressSize,     // Contiguous region size
        istable     : boolean,         // Flag a table entry
        level       : integer,         // Level of GPT lookup
        pa          : bits(NUM_PABITS) // PA uniquely identifying the GPT entry
    };

</div>
