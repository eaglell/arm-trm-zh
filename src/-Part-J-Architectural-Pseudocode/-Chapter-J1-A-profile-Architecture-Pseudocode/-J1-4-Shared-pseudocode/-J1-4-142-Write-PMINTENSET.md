##### ​J1.4.142 Write_PMINTENSET

##### J1.4.142 Write_PMINTENSET

<div>

    // Write_PMINTENSET()
    // ==================
    // System register write to PMINTENSET.
    func Write_PMINTENSET(value_in : bits(32))
    begin
        let write_mask : bits(32) = GetPMUWriteMask(FALSE)[31:0];
        PMINTENSET() = PMINTENSET() OR (value_in AND write_mask);
    end;

</div>
