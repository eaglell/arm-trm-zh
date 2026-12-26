##### ​J1.4.733 TRBCRManStopWrite

##### J1.4.733 TRBCRManStopWrite

<div>

    // TRBCRManStopWrite()
    // ===================
    // Called on a write of 1 to TRBCR.ManStop.
    func TRBCRManStopWrite()
    begin
        TraceUnitFlush();
        OtherTRBEManagementEvent(‘000011’);
        TryAssertTRBIRQ();
    end;

</div>
