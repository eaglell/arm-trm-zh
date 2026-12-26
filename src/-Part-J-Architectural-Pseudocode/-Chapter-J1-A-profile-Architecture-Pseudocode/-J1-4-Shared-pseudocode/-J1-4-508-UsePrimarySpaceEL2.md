##### ​J1.4.508 UsePrimarySpaceEL2

##### J1.4.508 UsePrimarySpaceEL2

<div>

    // UsePrimarySpaceEL2()
    // ====================
    // Checks whether Primary space is configured in the
    // MPAM3_EL3 and MPAM2_EL2 ALTSP control bits that affect
    // MPAM ALTSP use at EL2.
    func UsePrimarySpaceEL2() => boolean
    begin
        if MPAM3_EL3().ALTSP_HEN == ‘0’ then
            return MPAM3_EL3().ALTSP_HFC == ‘0’;
        end;
        return !MPAMIsEnabled() || MPAM2_EL2().ALTSP_EL2 == ‘0’;
    end;

</div>
