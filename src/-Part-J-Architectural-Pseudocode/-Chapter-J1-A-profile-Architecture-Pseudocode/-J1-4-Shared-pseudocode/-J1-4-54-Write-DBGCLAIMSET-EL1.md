##### ​J1.4.54 Write_DBGCLAIMSET_EL1

##### J1.4.54 Write_DBGCLAIMSET_EL1

<div>

    // Write_DBGCLAIMSET_EL1()
    // =======================
    // System register write to DBGCLAIMSET_EL1.
    func Write_DBGCLAIMSET_EL1(value_in : bits(64))
    begin
        DBGClaimTags = DBGClaimTags OR value_in[7:0];
    end;

</div>
