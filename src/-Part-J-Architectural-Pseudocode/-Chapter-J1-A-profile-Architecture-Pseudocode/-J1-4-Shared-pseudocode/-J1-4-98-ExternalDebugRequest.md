##### ​J1.4.98 ExternalDebugRequest

##### J1.4.98 ExternalDebugRequest

<div>

    // ExternalDebugRequest()
    // ======================
    func ExternalDebugRequest()
    begin
        if HaltingAllowed() then
            let is_async : boolean = TRUE;
            let fault : FaultRecord = NoFault();
            Halt(DebugHalt_EDBGRQ, is_async, fault);
        // Otherwise the CTI continues to assert the debug request until it is taken.
        end;
    end;

</div>
