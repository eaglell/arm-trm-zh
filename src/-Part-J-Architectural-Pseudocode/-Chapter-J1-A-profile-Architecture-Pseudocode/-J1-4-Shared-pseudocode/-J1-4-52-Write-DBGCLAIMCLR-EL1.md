##### ​J1.4.52 Write_DBGCLAIMCLR_EL1

##### J1.4.52 Write_DBGCLAIMCLR_EL1

<div>

    // Write_DBGCLAIMCLR_EL1()
    // =======================
    // System register write to DBGCLAIMCLR_EL1.
    func Write_DBGCLAIMCLR_EL1(value_in : bits(64))
    begin
        DBGClaimTags = DBGClaimTags AND NOT value_in[7:0];
    end;

</div>
