##### ​J1.4.13
IsG1ActivityMonitorOffsetImplemented

##### J1.4.13 IsG1ActivityMonitorOffsetImplemented

<div>

    // IsG1ActivityMonitorOffsetImplemented()
    // ======================================
    // Returns TRUE if a G1 activity monitor offset is implemented for the counter,
    // and FALSE otherwise.
    impdef func IsG1ActivityMonitorOffsetImplemented(i : integer) => boolean
    begin
        assert i >= 0 && i < 16;
        if IsFeatureImplemented(FEAT_AMUv1p1) then
            // Generated from AMCG1IDR_EL0.AMEVCNTOFF1<n>_EL2.
            return ((AMCG1IDR_OFFSET_MASK >> i) MOD 2) == 1;
        end;
        return FALSE;
    end;

</div>
