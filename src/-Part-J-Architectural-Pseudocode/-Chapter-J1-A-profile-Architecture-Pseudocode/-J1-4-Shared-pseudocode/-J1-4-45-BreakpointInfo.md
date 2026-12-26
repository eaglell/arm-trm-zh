##### ​J1.4.45 BreakpointInfo

##### J1.4.45 BreakpointInfo

<div>

    // BreakpointInfo
    // ==============
    // Breakpoint related fields.
    type BreakpointInfo of record {
        bptype : BreakpointType, // Type of breakpoint matched
        match : boolean,         // breakpoint match
        mismatch : boolean       // breakpoint mismatch
    };

</div>
