##### ​J1.4.632 Hint_WFI

##### J1.4.632 Hint_WFI

<div>

    // Hint_WFI()
    // ==========
    // Provides a hint indicating that the PE can enter a low-power state and
    // remain there until a wakeup event occurs.
    func Hint_WFI()
    begin
        if WFIWakeUpEvent() then
            // No further operation if a WFI wake-up event exists.
            EndOfInstruction(EndOfInstructionReason_Retired);
        end;
        var trap : boolean;
        var target_el : bits(2);
        (trap, target_el) = AArch64_CheckForWFxTrap(WFxType_WFI);
        if trap then
            if target_el == EL3 && EL3SDDUndef() then
                Undefined();
            end;
            AArch64_WFxTrap(WFxType_WFI, target_el);
        else
            WaitForInterrupt();
        end;
    end;

</div>
