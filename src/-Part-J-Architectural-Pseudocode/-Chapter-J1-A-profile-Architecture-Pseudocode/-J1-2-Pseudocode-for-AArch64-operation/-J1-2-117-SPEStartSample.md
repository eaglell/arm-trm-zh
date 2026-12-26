##### ​J1.2.117 SPEStartSample

##### J1.2.117 SPEStartSample

<div>

    // SPEStartSample()
    // ================
    // Called to start the sampling process. Returns TRUE if a new sample is to be collected, and
    // FALSE otherwise.
    func SPEStartSample() => boolean
    begin
        if !StatisticalProfilingEnabled() then
            return FALSE;
        end;
        PMUEvent(PMU_EVENT_SAMPLE_POP);
        if !SPEToCollectSample() then
            return FALSE;
        end;
        if SPESampleInFlight then
            SPESampleCollision();
            return FALSE;
        end;
        SPESampleInFlight = TRUE;
        SPEStartCounter(SPECounterPosTotalLatency);
        SPEStartCounter(SPECounterPosIssueLatency);
        SPESampleAddAddressPCVirtual();
        // Many operations are type other and not conditional, can save footprint
        // and overhead by having this as the default and not calling SPESampleOpOther
        // if conditional == FALSE
        SPESampleOpOther(FALSE);
        SPESampleAddContext();
        // Timestamp may be collected at any point in the sampling operation.
        // Collecting prior to execution is one possible choice.
        // This choice is IMPLEMENTATION DEFINED.
        SPESampleAddTimeStamp();
        return TRUE;
    end;

</div>
