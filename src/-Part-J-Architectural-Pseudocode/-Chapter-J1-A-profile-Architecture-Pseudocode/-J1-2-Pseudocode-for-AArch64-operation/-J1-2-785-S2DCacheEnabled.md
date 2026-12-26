##### ​J1.2.785 S2DCacheEnabled

##### J1.2.785 S2DCacheEnabled

<div>

    // S2DCacheEnabled()
    // =================
    // Returns TRUE if stage 2 Data access cacheability is enabled
    readonly func S2DCacheEnabled() => boolean
    begin
        return HCR_EL2().CD == ‘0’;
    end;

</div>
