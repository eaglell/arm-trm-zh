##### ​J1.2.54 DefaultSPEEvent

##### J1.2.54 DefaultSPEEvent

<div>

    // DefaultSPEEvent()
    // =================
    // Return the target ELx for an indirect write to PMBSR_ELx for an Other buffer management
    // event or anything other than a buffer management event.
    func DefaultSPEEvent() => bits(2)
    begin
        return ReportSPEEvent(Zeros{6}, ARBITRARY : bits(6));
    end;

</div>
