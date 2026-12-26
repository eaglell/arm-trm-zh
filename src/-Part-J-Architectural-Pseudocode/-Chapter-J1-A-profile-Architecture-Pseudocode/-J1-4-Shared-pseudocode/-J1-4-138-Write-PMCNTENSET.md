##### ​J1.4.138 Write_PMCNTENSET

##### J1.4.138 Write_PMCNTENSET

<div>

    // Write_PMCNTENSET()
    // ==================
    // System register write to PMCNTENSET.
    func Write_PMCNTENSET(value_in : bits(32))
    begin
        let write_mask : bits(32) = GetPMUWriteMask(FALSE)[31:0];
        PMCNTENSET() = PMCNTENSET() OR (value_in AND write_mask);
    end;

</div>
