##### ​J1.4.161 WatchpointInfo

##### J1.4.161 WatchpointInfo

<div>

    // WatchpointInfo
    // ==============
    // Watchpoint related fields.
    type WatchpointInfo of record {
        wptype : WatchpointType,     // Type of watchpoint matched
        maybe_false_match : boolean, // Watchpoint matches rounded range
        watchpt_num : integer,       // Matching watchpoint number
        value_match : boolean,       // Watchpoint match
        vaddress : bits(64)          // Matching Virtual Address
    };

</div>
