##### ​J1.4.489 AltPIDSecure

##### J1.4.489 AltPIDSecure

<div>

    // AltPIDSecure()
    // ==============
    // Compute PARTID space as either the primary PARTID space or
    // alternative PARTID space in the Secure Security state.
    // Helper for AltPARTIDSpace.
    func AltPIDSecure(el : bits(2), primaryPIDSpace : PARTIDSpaceType) => PARTIDSpaceType
    begin
        var PIDSpace : PARTIDSpaceType = primaryPIDSpace;
        case el of
            when EL0 =>
                if EL2Enabled() then
                    if ELIsInHost(EL0) then
                        if !UsePrimarySpaceEL2() then
                            PIDSpace = PIDSpace_NonSecure;
                        end;
                    elsif !UsePrimarySpaceEL10() then
                        PIDSpace = PIDSpace_NonSecure;
                    end;
                elsif MPAM3_EL3().ALTSP_HEN == ‘0’ && MPAM3_EL3().ALTSP_HFC == ‘1’ then
                    PIDSpace = PIDSpace_NonSecure;
                end;
            when EL1 =>
                if EL2Enabled() then
                    if !UsePrimarySpaceEL10() then
                        PIDSpace = PIDSpace_NonSecure;
                    end;
                elsif MPAM3_EL3().ALTSP_HEN == ‘0’ && MPAM3_EL3().ALTSP_HFC == ‘1’ then
                    PIDSpace = PIDSpace_NonSecure;
                end;
            when EL2 =>
                if !UsePrimarySpaceEL2() then
                    PIDSpace = PIDSpace_NonSecure;
                end;
            otherwise =>
                unreachable;
        end;
        return PIDSpace;
    end;

</div>
