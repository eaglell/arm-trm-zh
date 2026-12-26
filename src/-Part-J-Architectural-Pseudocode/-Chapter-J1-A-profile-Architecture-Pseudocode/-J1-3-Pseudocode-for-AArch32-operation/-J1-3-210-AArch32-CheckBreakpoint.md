##### ​J1.3.210 AArch32_CheckBreakpoint

##### J1.3.210 AArch32_CheckBreakpoint

<div>

    // AArch32_CheckBreakpoint()
    // =========================
    // Called before executing the instruction of length “size” bytes at “vaddress” in an AArch32
    // translation regime, when either debug exceptions are enabled, or halting debug is enabled
    // and halting is allowed.
    func AArch32_CheckBreakpoint(fault_in : FaultRecord, vaddress : bits(32),
                                 accdesc : AccessDescriptor, size : integer) => FaultRecord
    begin
        assert ELUsingAArch32(S1TranslationRegime());
        assert size IN {2, 4};
        var fault : FaultRecord = fault_in;
        var match : boolean = FALSE;
        var mismatch : boolean = FALSE;
        var brkptinfo : BreakpointInfo;
        for i = 0 to NUM_BREAKPOINTS - 1 do
            brkptinfo = AArch32_BreakpointMatch(i, vaddress, accdesc, size);
            match = match || brkptinfo.match;
            mismatch = mismatch || brkptinfo.mismatch;
        end;
        if match && HaltOnBreakpointOrWatchpoint() then
            let reason : bits(6) = DebugHalt_Breakpoint;
            Halt(reason);
        elsif (match || mismatch) then
            fault.statuscode = Fault_Debug;
            fault.debugmoe   = DebugException_Breakpoint;
            fault.vaddress   = ZeroExtend{64}(vaddress);
        end;
        return fault;
    end;

</div>
