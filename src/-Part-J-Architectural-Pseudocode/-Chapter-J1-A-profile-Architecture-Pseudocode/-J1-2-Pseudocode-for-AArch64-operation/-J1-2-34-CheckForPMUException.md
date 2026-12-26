##### ​J1.2.34 CheckForPMUException

##### J1.2.34 CheckForPMUException

<div>

    // CheckForPMUException()
    // ======================
    // Take a PMU exception if enabled, permitted, and unmasked.
    func CheckForPMUException()
    begin
        var enabled : boolean;
        var target_el : bits(2);
        var pmu_exception : boolean;
        var synchronous : boolean;
        (enabled, target_el) = PMUExceptionEnabled();
        if !enabled || PMUExceptionMasked(target_el, PSTATE.EL, PSTATE.PM) then
            pmu_exception = FALSE;
        else
            let include_r1 : boolean = TRUE;
            let include_r2 : boolean = TRUE;
            let include_r3 : boolean = TRUE;
            pmu_exception = CheckPMUOverflowCondition(PMUOverflowCondition_PMUException,
                                                      include_r1, include_r2, include_r3);
            synchronous = FALSE;
        end;
        if pmu_exception then
            let fsc : bits(5) = ‘00000’;
            TakeProfilingException(target_el, fsc, synchronous);
        end;
    end;

</div>
