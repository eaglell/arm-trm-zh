##### ​J1.2.786 S2ICacheEnabled

##### J1.2.786 S2ICacheEnabled

<div>

    // S2ICacheEnabled()
    // =================
    // Returns TRUE if stage 2 Instruction access cacheability is enabled
    readonly func S2ICacheEnabled() => boolean
    begin
        return HCR_EL2().ID == ‘0’;
    end;

</div>
