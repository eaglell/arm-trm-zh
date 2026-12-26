##### ​J1.4.111 ExtRegZeroPMUCounters

##### J1.4.111 ExtRegZeroPMUCounters

<div>

    // ExtRegZeroPMUCounters()
    // =======================
    // Zero set of counters specified by the mask in ‘val’, for external PMU access.
    func ExtRegZeroPMUCounters(val : bits(64), addrdesc : AddressDescriptor)
    begin
        let masked_val : bits(64) = val AND ExtRegGetPMUAccessMask(addrdesc);
        ApplyPMUZeroMask(masked_val);
        return;
    end;

</div>
