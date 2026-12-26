##### ​J1.2.86 SPEGetEventsPayloadSize

##### J1.2.86 SPEGetEventsPayloadSize

<div>

    // SPEGetEventsPayloadSize()
    // =========================
    // Returns the size in bytes of the Events packet payload as an integer.
    func SPEGetEventsPayloadSize() => integer{1..4}
    begin
        return ImpDefInt(“SPE Events packet payload size”) as integer{1..4};
    end;

</div>
