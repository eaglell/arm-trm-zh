##### ​J1.4.114 GetPMUCounterRange

##### J1.4.114 GetPMUCounterRange

<div>

    // GetPMUCounterRange()
    // ====================
    // Returns the range that a counter is currently in.
    func GetPMUCounterRange(n : integer) => PMUCounterRange
    begin
        let counters : integer = NUM_PMU_COUNTERS;
        let epmn : integer = UInt(EffectiveEPMN());
        let hpmn : integer = UInt(EffectiveHPMN());
        if n < hpmn then
            return PMUCounterRange_R1;
        elsif n < epmn then
            return PMUCounterRange_R2;
        elsif n < counters then
            assert IsFeatureImplemented(FEAT_PMUv3_EXTPMN);
            return PMUCounterRange_R3;
        elsif n == CYCLE_COUNTER_ID then
            return PMUCounterRange_R1;
        elsif n == INSTRUCTION_COUNTER_ID then
            assert IsFeatureImplemented(FEAT_PMUv3_ICNTR);
            return PMUCounterRange_R1;
        else
            unreachable;
        end;
    end;

</div>
