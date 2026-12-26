##### ​J1.4.140 Write_PMINTENCLR

##### J1.4.140 Write_PMINTENCLR

<div>

    // Write_PMINTENCLR()
    // ==================
    // System register write to PMINTENCLR.
    func Write_PMINTENCLR(value_in : bits(32))
    begin
        let write_mask : bits(32) = GetPMUWriteMask(FALSE)[31:0];
        PMINTENCLR() = PMINTENCLR() AND NOT (value_in AND write_mask);
    end;

</div>
