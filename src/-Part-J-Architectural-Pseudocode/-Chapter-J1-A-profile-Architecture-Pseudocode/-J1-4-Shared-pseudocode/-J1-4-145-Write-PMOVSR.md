##### ​J1.4.145 Write_PMOVSR

##### J1.4.145 Write_PMOVSR

<div>

    // Write_PMOVSR()
    // ==============
    // System register write to PMOVSR.
    func Write_PMOVSR(value_in : bits(32))
    begin
        let write_mask : bits(32) = GetPMUWriteMask(FALSE)[31:0];
        PMOVSR() = PMOVSR() AND NOT (value_in AND write_mask);
    end;

</div>
