##### ​J1.4.94 CheckPendingResetCatch

##### J1.4.94 CheckPendingResetCatch

<div>

    // CheckPendingResetCatch()
    // ========================
    // Check whether EDESR.RC has been set by a Reset Catch debug event
    func CheckPendingResetCatch()
    begin
        if HaltingAllowed() && EDESR().RC == ‘1’ then
            let is_async : boolean = TRUE;
            let fault : FaultRecord = NoFault();
            Halt(DebugHalt_ResetCatch, is_async, fault);
        end;
    end;

</div>
