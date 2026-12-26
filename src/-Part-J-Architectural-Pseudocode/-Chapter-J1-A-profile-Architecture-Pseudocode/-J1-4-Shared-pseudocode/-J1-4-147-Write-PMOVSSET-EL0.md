##### ​J1.4.147 Write_PMOVSSET_EL0

##### J1.4.147 Write_PMOVSSET_EL0

<div>

    // Write_PMOVSSET_EL0()
    // ====================
    // System register write to PMOVSSET_EL0.
    func Write_PMOVSSET_EL0(value_in : bits(64))
    begin
        let write_mask : bits(64) = GetPMUWriteMask(FALSE);
        PMOVSSET_EL0() = PMOVSSET_EL0() OR (value_in AND write_mask);
    end;

</div>
