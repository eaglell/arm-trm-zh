##### ​J1.4.506 PARTIDSpaceFromSS

##### J1.4.506 PARTIDSpaceFromSS

<div>

    // PARTIDSpaceFromSS()
    // ===================
    // Returns the primary PARTID space from the Security State.
    func PARTIDSpaceFromSS(security : SecurityState) => PARTIDSpaceType
    begin
        case security of
            when SS_NonSecure =>
                return PIDSpace_NonSecure;
            when SS_Root =>
                return PIDSpace_Root;
            when SS_Realm =>
                return PIDSpace_Realm;
            when SS_Secure =>
                return PIDSpace_Secure;
            otherwise =>
                unreachable;
        end;
    end;

</div>
