##### ​J1.4.663 WaitForEvent

##### J1.4.663 WaitForEvent

<div>

    // WaitForEvent()
    // ==============
    // PE optionally suspends execution until one of the following occurs:
    // - A WFE wakeup event.
    // - A reset.
    // - The implementation chooses to resume execution.
    // It is IMPLEMENTATION DEFINED whether restarting execution after the period of
    // suspension causes the Event Register to be cleared.
    func WaitForEvent()
    begin
        if Halted() then return; end;
        if !IsEventRegisterSet() then
            EnterLowPowerState();
        end;
        return;
    end;
    // WaitForEvent()
    // ==============
    // PE optionally suspends execution until one of the following occurs:
    // - A WFE wakeup event.
    // - A reset.
    // - The implementation chooses to resume execution.
    // - A Wait for Event with Timeout (WFET) is executing, and a local timeout event occurs
    // It is IMPLEMENTATION DEFINED whether restarting execution after the period of
    // suspension causes the Event Register to be cleared.
    func WaitForEvent(localtimeout : integer)
    begin
        if Halted() then return; end;
        if !(IsEventRegisterSet() || LocalTimeoutEvent(localtimeout)) then
            EnterLowPowerState();
        end;
        return;
    end;

</div>
