##### ​J1.4.488 AltPIDRealm

##### J1.4.488 AltPIDRealm

<div>

    // AltPIDRealm()
    // =============
    // Compute PARTID space as either the primary PARTID space or
    // alternative PARTID space in the Realm Security state.
    // Helper for AltPARTIDSpace.
    func AltPIDRealm(el : bits(2), primaryPIDSpace : PARTIDSpaceType) => PARTIDSpaceType
    begin
        var PIDSpace : PARTIDSpaceType = primaryPIDSpace;
        case el of
            when EL0 =>
                if ELIsInHost(EL0) then
                    if !UsePrimarySpaceEL2() then
                        PIDSpace = PIDSpace_NonSecure;
                    end;
                elsif !UsePrimarySpaceEL10() then
                    PIDSpace = PIDSpace_NonSecure;
                end;
            when EL1 =>
                if !UsePrimarySpaceEL10() then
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
