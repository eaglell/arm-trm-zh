##### ​J1.4.499 GetMPAM_PARTID_MAX

##### J1.4.499 GetMPAM_PARTID_MAX

<div>

    // GetMPAM_PARTID_MAX()
    // ====================
    // Returns the maximum supported PARTID value for the implemented MPAM version.
    func GetMPAM_PARTID_MAX() => integer
    begin
        return UInt(MPAMIDR_EL1().PARTID_MAX);
    end;

</div>
