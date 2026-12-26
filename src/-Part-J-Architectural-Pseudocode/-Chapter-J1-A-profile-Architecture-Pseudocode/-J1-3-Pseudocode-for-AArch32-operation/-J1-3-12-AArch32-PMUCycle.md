##### ​J1.3.12 AArch32_PMUCycle

##### J1.3.12 AArch32_PMUCycle

<div>

    // AArch32_PMUCycle()
    // ==================
    // Called at the end of each cycle to increment event counters and
    // check for PMU overflow. In pseudocode, a cycle ends after the
    // execution of the operational pseudocode.
    func AArch32_PMUCycle()
    begin
        if HaveAArch64() then
            AArch64_PMUCycle();
            return;
        end;
        if !IsFeatureImplemented(FEAT_PMUv3) then
            return;
        end;
        if ((!IsWFIsleep && !IsWFEsleep) || (!IsFeatureImplemented(FEAT_PMUv3p9) &&
                                            ImpDefBool(“PMU counts cycles in WFI or WFE state”))) then
            PMUEvent(PMU_EVENT_CPU_CYCLES);
        end;
        let counters : integer = NUM_PMU_COUNTERS;
        var Vm : integer = 0;
        if counters != 0 then
            for idx = 0 to counters - 1 do
                if CountPMUEvents(idx) then
                    let accumulated : integer = PMUEventAccumulator[[idx]];
                    if (idx MOD 2) == 0 then Vm = 0; end;
                    Vm = AArch32_IncrementEventCounter(idx, accumulated, Vm);
                end;
                PMUEventAccumulator[[idx]] = 0;
            end;
        end;
        AArch32_IncrementCycleCounter();
        CheckForPMUOverflow();
    end;

</div>
