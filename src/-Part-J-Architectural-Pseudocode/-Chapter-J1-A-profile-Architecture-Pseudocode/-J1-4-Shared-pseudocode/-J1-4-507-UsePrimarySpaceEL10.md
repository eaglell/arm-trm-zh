##### ​J1.4.507 UsePrimarySpaceEL10

##### J1.4.507 UsePrimarySpaceEL10

<div>

    // UsePrimarySpaceEL10()
    // =====================
    // Checks whether Primary space is configured in the
    // MPAM3_EL3 and MPAM2_EL2 ALTSP control bits that affect
    // MPAM ALTSP use at EL1 and EL0.
    func UsePrimarySpaceEL10() => boolean
    begin
        if MPAM3_EL3().ALTSP_HEN == ‘0’ then
            return MPAM3_EL3().ALTSP_HFC == ‘0’;
        end;
        return !MPAMIsEnabled() || !EL2Enabled() || MPAM2_EL2().ALTSP_HFC == ‘0’;
    end;

</div>
