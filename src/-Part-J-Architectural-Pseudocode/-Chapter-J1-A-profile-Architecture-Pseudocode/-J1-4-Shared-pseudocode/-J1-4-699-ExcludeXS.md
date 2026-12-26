##### ​J1.4.699 ExcludeXS

##### J1.4.699 ExcludeXS

<div>

    // ExcludeXS()
    // ===========
    // Returns TRUE if a TLBI maintenance instruction without the nXS qualifier executed at EL1
    // behaves in the same way as the corresponding TLBI maintenance instruction with the nXS qualifier.
    func ExcludeXS() => boolean
    begin
        return (IsFeatureImplemented(FEAT_XS) && PSTATE.EL == EL1 &&
                IsHCRXEL2Enabled() && HCRX_EL2().FnXS == ‘1’);
    end;

</div>
