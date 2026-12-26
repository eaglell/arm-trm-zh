##### ​J1.4.53 Write_DBGCLAIMSET

##### J1.4.53 Write_DBGCLAIMSET

<div>

    // Write_DBGCLAIMSET()
    // ===================
    // System register write to DBGCLAIMSET.
    func Write_DBGCLAIMSET(value_in : bits(32))
    begin
        DBGClaimTags = DBGClaimTags OR value_in[7:0];
    end;

</div>
