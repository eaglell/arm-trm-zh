##### ​J1.4.146 Write_PMOVSSET

##### J1.4.146 Write_PMOVSSET

<div>

    // Write_PMOVSSET()
    // ================
    // System register write to PMOVSSET.
    func Write_PMOVSSET(value_in : bits(32))
    begin
        let write_mask : bits(32) = GetPMUWriteMask(FALSE)[31:0];
        PMOVSSET() = PMOVSSET() OR (value_in AND write_mask);
    end;

</div>
