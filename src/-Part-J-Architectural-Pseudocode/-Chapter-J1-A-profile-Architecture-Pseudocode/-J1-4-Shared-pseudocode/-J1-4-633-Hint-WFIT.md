##### ​J1.4.633 Hint_WFIT

##### J1.4.633 Hint_WFIT

<div>

    // Hint_WFIT()
    // ===========
    // Provides a hint indicating that the PE can enter a low-power state and
    // remain there until a wakeup event occurs or, for WFIT, a local timeout
    // event is generated when the virtual timer value equals or exceeds the
    // supplied threshold value.
    func Hint_WFIT(localtimeout : integer)
    begin
        if WFIWakeUpEvent() || LocalTimeoutEvent(localtimeout) then
            // No further operation if a WFI wake-up event exists or the local timeout has expired.
            EndOfInstruction(EndOfInstructionReason_Retired);
        end;
        var trap : boolean;
        var target_el : bits(2);
        (trap, target_el) = AArch64_CheckForWFxTrap(WFxType_WFIT);
        if trap then
            if target_el == EL3 && EL3SDDUndef() then
                Undefined();
            end;
            AArch64_WFxTrap(WFxType_WFIT, target_el);
        else
            WaitForInterrupt(localtimeout);
        end;
    end;

</div>
