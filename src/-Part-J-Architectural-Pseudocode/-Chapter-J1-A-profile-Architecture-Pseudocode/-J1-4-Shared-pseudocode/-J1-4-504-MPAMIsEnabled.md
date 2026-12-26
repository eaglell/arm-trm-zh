##### ​J1.4.504 MPAMIsEnabled

##### J1.4.504 MPAMIsEnabled

<div>

    // MPAMIsEnabled()
    // ===============
    // Returns TRUE if MPAM is enabled.
    func MPAMIsEnabled() => boolean
    begin
        let el : bits(2) = HighestEL();
        if IsFeatureImplemented(FEAT_MPAMv2) then
            case el of
                when EL3 => return MPAMCTL_EL3().MPAMEN == ‘1’;
                when EL2 => return MPAMCTL_EL2().MPAMEN == ‘1’;
                when EL1 => return MPAMCTL_EL1().MPAMEN == ‘1’;
            end;
        end;
        case el of
            when EL3 => return MPAM3_EL3().MPAMEN == ‘1’;
            when EL2 => return MPAM2_EL2().MPAMEN == ‘1’;
            when EL1 => return MPAM1_EL1().MPAMEN == ‘1’;
        end;
    end;

</div>
