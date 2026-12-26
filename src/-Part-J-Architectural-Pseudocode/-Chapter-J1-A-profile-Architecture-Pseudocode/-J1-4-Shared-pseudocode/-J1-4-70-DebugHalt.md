##### ​J1.4.70 DebugHalt

##### J1.4.70 DebugHalt

<div>

    // DebugHalt
    // =========
    // Reason codes for entry to Debug state
    constant DebugHalt_Breakpoint : bits(6)      = ‘000111’;
    constant DebugHalt_EDBGRQ : bits(6)          = ‘010011’;
    constant DebugHalt_Step_Normal : bits(6)     = ‘011011’;
    constant DebugHalt_Step_Exclusive : bits(6)  = ‘011111’;
    constant DebugHalt_OSUnlockCatch : bits(6)   = ‘100011’;
    constant DebugHalt_ResetCatch : bits(6)      = ‘100111’;
    constant DebugHalt_Watchpoint : bits(6)      = ‘101011’;
    constant DebugHalt_HaltInstruction : bits(6) = ‘101111’;
    constant DebugHalt_SoftwareAccess : bits(6)  = ‘110011’;
    constant DebugHalt_ExceptionCatch : bits(6)  = ‘110111’;
    constant DebugHalt_Step_NoSyndrome : bits(6) = ‘111011’;

</div>
