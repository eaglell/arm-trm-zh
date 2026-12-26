##### ​J1.4.494 GenMPAMTRBE

##### J1.4.494 GenMPAMTRBE

<div>

    // GenMPAMTRBE()
    // =============
    // Returns MPAMinfo for Trace Buffer Unit in external mode.
    func GenMPAMTRBE() => MPAMinfo
    begin
        assert !SelfHostedTraceEnabled();
        var pspace : PARTIDSpaceType;
        if IsFeatureImplemented(FEAT_MPAMv2) then
            if !IsFeatureImplemented(FEAT_TRBE_MPAM) || TRBMPAM_EL1().EN == ‘0’ then
                return DefaultMPAMInfo();
            end;
        else
            case TRBMAR_EL1().PAS of
                when ‘00’ => pspace = PIDSpace_Secure;
                when ‘01’ => pspace = PIDSpace_NonSecure;
                when ‘10’ => pspace = PIDSpace_Root;
                when ‘11’ => pspace = PIDSpace_Realm;
            end;
            if !IsFeatureImplemented(FEAT_TRBE_MPAM) || TRBMPAM_EL1().EN == ‘0’ then
                return DefaultMPAMInfo(pspace);
            end;
        end;
        assert IsFeatureImplemented(FEAT_TRBE_MPAM);
        var mpaminfo : MPAMinfo;
        if !IsFeatureImplemented(FEAT_MPAMv2) then mpaminfo.mpam_sp = pspace; end;
        mpaminfo.partid = TRBMPAM_EL1().PARTID;
        var partid_out_of_range : boolean = FALSE;
        // When the PARTID is out-of-range, the behavior is a CONSTRAINED UNPREDICTABLE choice of:
        //     - Replace the out-of-range PARTID with any in-range PARTID
        //     - Replace the out-of-range PARTID with the default PARTID
        let partid_max : integer = GetMPAM_PARTID_MAX();
        if UInt(mpaminfo.partid) > partid_max then
            partid_out_of_range = TRUE;
            var c : Constraint;
            var partid : integer;
            (c, partid) = ConstrainUnpredictableInteger(0, partid_max,
                                                        Unpredictable_OUT_OF_RANGE_ID);
            assert c IN {Constraint_DEFAULT_ID, Constraint_ANY_ID};
            case c of
                when Constraint_DEFAULT_ID => mpaminfo.partid = DEFAULT_PARTID;
                when Constraint_ANY_ID     => mpaminfo.partid = partid[15:0];
            end;
        end;
        if partid_out_of_range && ConstrainUnpredictableBool(Unpredictable_USE_DEFAULT_PMG) then
            mpaminfo.pmg = DEFAULT_PMG;
        else
            mpaminfo.pmg = (if IsFeatureImplemented(FEAT_MPAMv2) then
                                TRBMPAM_EL1().MPAMv2.PMG
                            else
                                ZeroExtend{16}(TRBMPAM_EL1().MPAMv0or1px.PMG));
        end;
        let pmg_max : integer = GetMPAM_PMG_MAX();
        if UInt(mpaminfo.pmg) > pmg_max then
            var c : Constraint;
            var pmg : integer;
            (c, pmg) = ConstrainUnpredictableInteger(0, pmg_max,
                                                     Unpredictable_OUT_OF_RANGE_ID);
            assert c IN {Constraint_DEFAULT_ID, Constraint_ANY_ID};
            case c of
                when Constraint_DEFAULT_ID => mpaminfo.pmg = DEFAULT_PMG;
                when Constraint_ANY_ID     => mpaminfo.pmg = pmg[15:0];
            end;
        end;
        return mpaminfo;
    end;

</div>
