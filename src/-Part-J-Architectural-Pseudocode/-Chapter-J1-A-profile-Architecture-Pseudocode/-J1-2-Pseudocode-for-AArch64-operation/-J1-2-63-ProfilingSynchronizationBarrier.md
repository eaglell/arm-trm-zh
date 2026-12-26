##### ​J1.2.63
ProfilingSynchronizationBarrier

##### J1.2.63 ProfilingSynchronizationBarrier

<div>

    // ProfilingSynchronizationBarrier()
    // =================================
    // Barrier to ensure that all existing profiling data has been formatted, and profiling buffer
    // addresses have been translated such that writes to the profiling buffer have been initiated.
    // A following DSB completes when writes to the profiling buffer have completed.
    impdef func ProfilingSynchronizationBarrier()
    begin
        return;
    end;

</div>
