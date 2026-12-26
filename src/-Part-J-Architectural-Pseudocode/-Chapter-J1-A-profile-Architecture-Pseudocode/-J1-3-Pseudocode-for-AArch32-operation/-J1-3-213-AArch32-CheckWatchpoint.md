##### ​J1.3.213 AArch32_CheckWatchpoint

##### J1.3.213 AArch32_CheckWatchpoint

<div>

    // AArch32_CheckWatchpoint()
    // =========================
    // Called before accessing the memory location of “size” bytes at “address”,
    // when either debug exceptions are enabled for the access, or halting debug
    // is enabled and halting is allowed.
    func AArch32_CheckWatchpoint(fault_in : FaultRecord, vaddress : bits(32),
                                 accdesc : AccessDescriptor, size : integer) => FaultRecord
    begin
        assert ELUsingAArch32(S1TranslationRegime());
        var fault : FaultRecord = fault_in;
        var match : boolean = FALSE;
        if !IsWatchpointableAccess(accdesc) then
            return fault;
        end;
        for i = 0 to NUM_WATCHPOINTS - 1 do
            let watchptinfo : WatchpointInfo = AArch32_WatchpointMatch(i, vaddress, size, accdesc);
            match = match || watchptinfo.value_match;
        end;
        if match && HaltOnBreakpointOrWatchpoint() then
            let reason : bits(6) = DebugHalt_Watchpoint;
            EDWAR()  = ZeroExtend{64}(vaddress);
            Halt(reason);
        elsif match then
            fault.statuscode = Fault_Debug;
            fault.debugmoe   = DebugException_Watchpoint;
            fault.vaddress   = ZeroExtend{64}(vaddress);
        end;
        return fault;
    end;

</div>
