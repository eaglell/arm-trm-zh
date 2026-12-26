##### ​J1.4.144 Write_PMOVSCLR_EL0

##### J1.4.144 Write_PMOVSCLR_EL0

<div>

    // Write_PMOVSCLR_EL0()
    // ====================
    // System register write to PMOVSCLR_EL0.
    func Write_PMOVSCLR_EL0(value_in : bits(64))
    begin
        let write_mask : bits(64) = GetPMUWriteMask(FALSE);
        PMOVSCLR_EL0() = PMOVSCLR_EL0() AND NOT (value_in AND write_mask);
    end;

</div>
