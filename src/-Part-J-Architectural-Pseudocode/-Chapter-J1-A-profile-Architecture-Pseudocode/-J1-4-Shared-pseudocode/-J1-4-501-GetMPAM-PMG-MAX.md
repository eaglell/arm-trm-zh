##### ​J1.4.501 GetMPAM_PMG_MAX

##### J1.4.501 GetMPAM_PMG_MAX

<div>

    // GetMPAM_PMG_MAX()
    // =================
    // Returns the maximum supported PMG value for the implemented MPAM version.
    func GetMPAM_PMG_MAX() => integer
    begin
        if IsFeatureImplemented(FEAT_MPAMv2) then
            return UInt(MPAMIDR_EL1().MPAMv2.PMG_MAX);
        end;
        return UInt(MPAMIDR_EL1().MPAMv0or1px.PMG_MAX);
    end;

</div>
