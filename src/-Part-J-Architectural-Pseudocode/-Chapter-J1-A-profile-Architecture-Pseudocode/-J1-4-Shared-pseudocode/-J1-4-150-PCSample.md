##### ​J1.4.150 PCSample

##### J1.4.150 PCSample

<div>

    // PCSample
    // ========
    type PCSample of record {
        valid : boolean,
        pc : bits(64),
        el : bits(2),
        rw : bit,
        ss : SecurityState,
        has_el2 : boolean,
        contextidr : bits(32),
        contextidr_el2 : bits(32),
        el0h : boolean,
        vmid : bits(MAX_VMIDBITS)
    };
    var pc_sample : PCSample;

</div>
