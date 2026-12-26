##### ​J1.4.89 CheckHaltingStep

##### J1.4.89 CheckHaltingStep

<div>

    // CheckHaltingStep()
    // ==================
    // Check whether EDESR.SS has been set by Halting Step
    func CheckHaltingStep(is_async : boolean)
    begin
        let step_enabled : boolean = EDECR().SS == ‘1’ && HaltingAllowed();
        let active_pending : boolean = step_enabled && EDESR().SS == ‘1’;
        if active_pending then
            let fault : FaultRecord = NoFault();
            Halt(DebugHalt_Step_NoSyndrome, is_async, fault);
        end;
        if step_enabled then ShouldAdvanceHS = TRUE; end;
        return;
    end;

</div>
