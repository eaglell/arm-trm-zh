##### ​J1.4.92 CheckPendingExceptionCatch

##### J1.4.92 CheckPendingExceptionCatch

<div>

    // CheckPendingExceptionCatch()
    // ============================
    // Check whether EDESR.EC has been set by an Exception Catch debug event.
    func CheckPendingExceptionCatch(is_async : boolean)
    begin
        if IsFeatureImplemented(FEAT_Debugv8p8) && HaltingAllowed() && EDESR().EC == ‘1’ then
            let fault : FaultRecord = NoFault();
            Halt(DebugHalt_ExceptionCatch, is_async, fault);
        end;
    end;

</div>
