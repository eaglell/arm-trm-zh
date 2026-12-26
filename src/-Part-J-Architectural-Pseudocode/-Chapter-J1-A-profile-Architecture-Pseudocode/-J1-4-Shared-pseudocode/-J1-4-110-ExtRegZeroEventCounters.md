##### ​J1.4.110 ExtRegZeroEventCounters

##### J1.4.110 ExtRegZeroEventCounters

<div>

    // ExtRegZeroEventCounters()
    // =========================
    // Zero all the event counters.
    // Called on an external PMU write to PMCR_EL0 that writes ‘1’ to PMCR_EL0.P.
    func ExtRegZeroEventCounters(addrdesc : AddressDescriptor)
    begin
        ExtRegZeroPMUCounters(Zeros{33} :: Ones{31}, addrdesc);
    end;

</div>
