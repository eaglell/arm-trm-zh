##### ​J1.2.116 SPEStartCounter

##### J1.2.116 SPEStartCounter

<div>

    // SPEStartCounter()
    // =================
    // Enables incrementing of the counter at the passed index when SPECycle is called.
    func SPEStartCounter(counter_index : integer)
    begin
        assert counter_index < SPEMaxCounters;
        SPESampleCounterPending[[counter_index]] = TRUE;
    end;

</div>
