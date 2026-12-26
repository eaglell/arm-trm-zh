##### ​J1.4.661 WFIWakeUpEvent

##### J1.4.661 WFIWakeUpEvent

<div>

    // WFIWakeUpEvent()
    // ================
    // Returns TRUE if a WFI wake-up event exists.
    func WFIWakeUpEvent() => boolean
    begin
        return AArch64_InterruptPending() || ImpDefWFIWakeUpEvent();
    end;

</div>
