##### ​J1.4.141 Write_PMINTENCLR_EL1

##### J1.4.141 Write_PMINTENCLR_EL1

<div>

    // Write_PMINTENCLR_EL1()
    // ======================
    // System register write to PMINTENCLR_EL1.
    func Write_PMINTENCLR_EL1(value_in : bits(64))
    begin
        let write_mask : bits(64) = GetPMUWriteMask(FALSE);
        PMINTENCLR_EL1() = PMINTENCLR_EL1() AND NOT (value_in AND write_mask);
    end;

</div>
