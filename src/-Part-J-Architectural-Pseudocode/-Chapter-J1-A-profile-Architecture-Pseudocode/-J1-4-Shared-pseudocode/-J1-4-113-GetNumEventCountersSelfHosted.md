##### ​J1.4.113
GetNumEventCountersSelfHosted

##### J1.4.113 GetNumEventCountersSelfHosted

<div>

    // GetNumEventCountersSelfHosted()
    // ===============================
    // Return the number of event counters that can be accessed by the Self-hosted software.
    func GetNumEventCountersSelfHosted() => integer
    begin
        if IsFeatureImplemented(FEAT_PMUv3_EXTPMN) then
            return UInt(EffectiveEPMN());
        else
            return NUM_PMU_COUNTERS;
        end;
    end;

</div>
