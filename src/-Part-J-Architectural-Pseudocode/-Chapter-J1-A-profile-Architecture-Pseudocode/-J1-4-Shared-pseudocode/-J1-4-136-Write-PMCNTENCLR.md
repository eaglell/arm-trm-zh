##### ​J1.4.136 Write_PMCNTENCLR

##### J1.4.136 Write_PMCNTENCLR

<div>

    // Write_PMCNTENCLR()
    // ==================
    // System register write to PMCNTENCLR.
    func Write_PMCNTENCLR(value_in : bits(32))
    begin
        let write_mask : bits(32) = GetPMUWriteMask(FALSE)[31:0];
        PMCNTENCLR() = PMCNTENCLR() AND NOT (value_in AND write_mask);
    end;

</div>
