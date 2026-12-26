##### ​J1.2.118 SPEStopCounter

##### J1.2.118 SPEStopCounter

<div>

    // SPEStopCounter()
    // ================
    // Disables incrementing of the counter at the passed index when SPECycle is called.
    func SPEStopCounter(counter_index : integer)
    begin
        SPESampleCounterValid[[counter_index]] = TRUE;
        SPESampleCounterPending[[counter_index]] = FALSE;
    end;

</div>
