##### ​J1.4.664 WaitForInterrupt

##### J1.4.664 WaitForInterrupt

<div>

    // WaitForInterrupt()
    // ==================
    // PE optionally suspends execution until one of the following occurs:
    // - A WFI wakeup event.
    // - A reset.
    // - The implementation chooses to resume execution.
    func WaitForInterrupt()
    begin
        if Halted() then return; end;
        EnterLowPowerState();
        return;
    end;
    // WaitForInterrupt()
    // ==================
    // PE optionally suspends execution until one of the following occurs:
    // - A WFI wakeup event.
    // - A reset.
    // - The implementation chooses to resume execution.
    // - A Wait for Interrupt with Timeout (WFIT) is executing, and a local timeout event occurs.
    func WaitForInterrupt(localtimeout : integer)
    begin
        if Halted() then return; end;
        if !LocalTimeoutEvent(localtimeout) then
            EnterLowPowerState();
        end;
        return;
    end;

</div>
