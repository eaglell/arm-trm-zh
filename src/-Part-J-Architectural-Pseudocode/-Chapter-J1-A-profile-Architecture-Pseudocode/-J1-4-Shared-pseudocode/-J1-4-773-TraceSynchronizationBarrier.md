##### ​J1.4.773
TraceSynchronizationBarrier

##### J1.4.773 TraceSynchronizationBarrier

<div>

    // TraceSynchronizationBarrier()
    // =============================
    // Barrier instruction that preserves the relative order of accesses to System
    // registers due to trace operations and other accesses to the same registers.
    // When FEAT_TRBE is implemented, a TraceSynchronizationBarrier also acts as a memory
    // barrier operation to flush any trace data generated by the trace unit, such that
    // a subsequent Data Synchronization Barrier does not complete until the trace data
    // has been written to memory.
    func TraceSynchronizationBarrier()
    begin
        if IsFeatureImplemented(FEAT_TRBE) && !TraceAllowed(PSTATE.EL) then
            TraceUnitFlush();
        end;
        return;
    end;

</div>
