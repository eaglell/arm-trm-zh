##### ​J1.4.69 DRPSInstruction

##### J1.4.69 DRPSInstruction

<div>

    // DRPSInstruction()
    // =================
    // Operation of the A64 DRPS and T32 ERET instructions in Debug state
    func DRPSInstruction()
    begin
        SynchronizeContext();
        DebugRestorePSR();
        return;
    end;

</div>
