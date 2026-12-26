##### ​J1.4.739 DefaultTRBEEvent

##### J1.4.739 DefaultTRBEEvent

<div>

    // DefaultTRBEEvent()
    // ==================
    // Return the target ELx for an indirect write to TRBSR_ELx for an Other buffer management
    // event or anything other than a buffer management event.
    func DefaultTRBEEvent() => bits(2)
    begin
        return ReportTRBEEvent(Zeros{6}, ARBITRARY : bits(6));
    end;

</div>
