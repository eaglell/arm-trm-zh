##### ​J1.4.143 Write_PMINTENSET_EL1

##### J1.4.143 Write_PMINTENSET_EL1

<div>

    // Write_PMINTENSET_EL1()
    // ======================
    // System register write to PMINTENSET_EL1.
    func Write_PMINTENSET_EL1(value_in : bits(64))
    begin
        let write_mask : bits(64) = GetPMUWriteMask(FALSE);
        PMINTENSET_EL1() = PMINTENSET_EL1() OR (value_in AND write_mask);
    end;

</div>
