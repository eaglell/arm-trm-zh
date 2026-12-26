##### ​J1.4.12
IsG1ActivityMonitorImplemented

##### J1.4.12 IsG1ActivityMonitorImplemented

<div>

    // IsG1ActivityMonitorImplemented()
    // ================================
    // Returns TRUE if a G1 activity monitor is implemented for the counter
    // and FALSE otherwise.
    impdef func IsG1ActivityMonitorImplemented(i : integer) => boolean
    begin
        assert i >= 0 && i < 16;
        if IsFeatureImplemented(FEAT_AMUv1p1) then
            // Generated from AMCG1IDR_EL0.AMEVCNTR1<n>_EL0.
            return ((AMCG1IDR_COUNTER_MASK >> i) MOD 2) == 1;
        end;
        return i < NUM_AMU_CG1_MONITORS;
    end;

</div>
