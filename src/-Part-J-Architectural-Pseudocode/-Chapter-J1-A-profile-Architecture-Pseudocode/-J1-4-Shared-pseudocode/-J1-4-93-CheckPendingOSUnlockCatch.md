##### ​J1.4.93 CheckPendingOSUnlockCatch

##### J1.4.93 CheckPendingOSUnlockCatch

<div>

    // CheckPendingOSUnlockCatch()
    // ===========================
    // Check whether EDESR.OSUC has been set by an OS Unlock Catch debug event
    func CheckPendingOSUnlockCatch()
    begin
        if HaltingAllowed() && EDESR().OSUC == ‘1’ then
            let is_async : boolean = TRUE;
            let fault : FaultRecord = NoFault();
            Halt(DebugHalt_OSUnlockCatch, is_async, fault);
        end;
    end;

</div>
