##### ​J1.4.135 SysRegZeroPMUCounters

##### J1.4.135 SysRegZeroPMUCounters

<div>

    // SysRegZeroPMUCounters()
    // =======================
    // Zero set of counters specified by the mask in ‘val’, for System register access.
    // For a System register write to PMZR_EL0, ‘val’ is the value passed in X<t>.
    func SysRegZeroPMUCounters(val : bits(64))
    begin
        let masked_val : bits(64) = val AND GetPMUWriteMask(TRUE);
        ApplyPMUZeroMask(masked_val);
        return;
    end;

</div>
