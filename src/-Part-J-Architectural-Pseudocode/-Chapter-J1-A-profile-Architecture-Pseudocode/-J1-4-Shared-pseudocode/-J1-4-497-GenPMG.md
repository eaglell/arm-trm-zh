##### ​J1.4.497 GenPMG

##### J1.4.497 GenPMG

<div>

    // GenPMG()
    // ========
    // Returns PMG for Exception level el.
    // if mpamdata.sm is TRUE then PMG is from MPAMSM_EL1.
    // If mpamdata.ind is TRUE and alternative id is enabled, then the PMG is from MPAMn_ELx.altPMG.
    // Otherwise, PMG is from MPAMn_ELx.
    // If PARTID generation (GenPARTID) encountered an error, GenPMG() should be
    // called with partid_err as TRUE.
    func GenPMG(el : bits(2), mpamdata : MPAMdata, partid_err : boolean) => PMGType
    begin
        if (!IsFeatureImplemented(FEAT_MPAMv2) && partid_err &&
              ConstrainUnpredictableBool(Unpredictable_USE_DEFAULT_PMG)) then
            return DEFAULT_PMG;
        end;
        let groupel : PMGType = GetMPAM_PMG(el, mpamdata);
        let pmg_max : integer = GetMPAM_PMG_MAX();
        if UInt(groupel) <= pmg_max then
            return groupel;
        end;
        return DEFAULT_PMG;
    end;

</div>
