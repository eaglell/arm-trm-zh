##### ​J1.2.187 WaitForEventUntilDelay

##### J1.2.187 WaitForEventUntilDelay

<div>

    // WaitForEventUntilDelay()
    // ========================
    // Returns TRUE if WaitForEvent() returns before WFE trap delay expires, including potentially
    // some IMPLEMENTATION SPECIFIC additional delay, FALSE otherwise.
    impdef func WaitForEventUntilDelay(delay_enabled : boolean, delay : integer) => boolean
    begin
        return FALSE;
    end;

</div>
