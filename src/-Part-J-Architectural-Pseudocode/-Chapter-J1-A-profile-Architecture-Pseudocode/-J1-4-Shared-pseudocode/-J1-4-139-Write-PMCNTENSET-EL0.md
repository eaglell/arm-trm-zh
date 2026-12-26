##### ​J1.4.139 Write_PMCNTENSET_EL0

##### J1.4.139 Write_PMCNTENSET_EL0

<div>

    // Write_PMCNTENSET_EL0()
    // ======================
    // System register write to PMCNTENSET_EL0.
    func Write_PMCNTENSET_EL0(value_in : bits(64))
    begin
        let write_mask : bits(64) = GetPMUWriteMask(FALSE);
        PMCNTENSET_EL0() = PMCNTENSET_EL0() OR (value_in AND write_mask);
    end;

</div>
