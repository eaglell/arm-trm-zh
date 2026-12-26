##### ​J1.3.34 DebugException

##### J1.3.34 DebugException

<div>

    // DebugException
    // ==============
    // Reason codes for debug exceptions, taken to AArch32
    constant DebugException_Breakpoint : bits(4)  = ‘0001’;
    constant DebugException_BKPT : bits(4)        = ‘0011’;
    constant DebugException_VectorCatch : bits(4) = ‘0101’;
    constant DebugException_Watchpoint : bits(4)  = ‘1010’;

</div>
