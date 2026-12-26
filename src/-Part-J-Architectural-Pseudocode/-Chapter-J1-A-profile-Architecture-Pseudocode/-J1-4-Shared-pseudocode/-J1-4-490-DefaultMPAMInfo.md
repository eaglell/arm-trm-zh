##### ​J1.4.490 DefaultMPAMInfo

##### J1.4.490 DefaultMPAMInfo

<div>

    // DefaultMPAMInfo()
    // =================
    // Returns default MPAM info.
    func DefaultMPAMInfo() => MPAMinfo
    begin
        assert IsFeatureImplemented(FEAT_MPAMv2);
        var defaultinfo : MPAMinfo;
        defaultinfo.partid = DEFAULT_PARTID;
        defaultinfo.pmg    = DEFAULT_PMG;
        return defaultinfo;
    end;
    // DefaultMPAMInfo()
    // =================
    // Returns default MPAM info.  The partidspace argument sets
    // the PARTID space of the default MPAM information returned.
    func DefaultMPAMInfo(partidspace : PARTIDSpaceType) => MPAMinfo
    begin
        assert !IsFeatureImplemented(FEAT_MPAMv2);
        var defaultinfo : MPAMinfo;
        defaultinfo.mpam_sp = partidspace;
        defaultinfo.partid  = DEFAULT_PARTID;
        defaultinfo.pmg     = DEFAULT_PMG;
        return defaultinfo;
    end;

</div>
