##### ​J1.4.636 ImpDefWFIWakeUpEvent

##### J1.4.636 ImpDefWFIWakeUpEvent

<div>

    // ImpDefWFIWakeUpEvent()
    // ======================
    // Returns TRUE if an IMPLEMENTATION DEFINED WFI wake-up event exists,
    // or if the implementation chooses not to enter/remain in WFI low-power state.
    impdef func ImpDefWFIWakeUpEvent() => boolean
    begin
        return FALSE;
    end;

</div>
