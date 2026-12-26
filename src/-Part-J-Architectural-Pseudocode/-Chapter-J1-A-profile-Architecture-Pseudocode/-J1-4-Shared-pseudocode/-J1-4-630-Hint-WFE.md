##### ​J1.4.630 Hint_WFE

##### J1.4.630 Hint_WFE

<div>

    // Hint_WFE()
    // ==========
    // Provides a hint indicating that the PE can enter a low-power state and
    // remain there until a wakeup event occurs.
    func Hint_WFE()
    begin
        if IsEventRegisterSet() then
            ClearEventRegister();
            return;
        end;
        var trap : boolean;
        var target_el : bits(2);
        (trap, target_el) = AArch64_CheckForWFxTrap(WFxType_WFE);
        if trap then
            if IsFeatureImplemented(FEAT_TWED) then
                // Determine if trap delay is enabled and delay amount
                var delay_enabled : boolean;
                var delay : integer;
                (delay_enabled, delay) = WFETrapDelay(target_el);
                if WaitForEventUntilDelay(delay_enabled, delay) then
                    // Event arrived before delay
                    return;
                end;
            end;
            // Proceed with trapping
            if target_el == EL3 && EL3SDDUndef() then
                Undefined();
            else
                AArch64_WFxTrap(WFxType_WFE, target_el);
            end;
        else
            WaitForEvent();
        end;
    end;

</div>
