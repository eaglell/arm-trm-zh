##### ​J1.4.538 EL3SDDUndefPriority

##### J1.4.538 EL3SDDUndefPriority

<div>

    // EL3SDDUndefPriority()
    // =====================
    // Returns TRUE if in Debug state, EDSCR.SDD is set, and an EL3 trap by an
    // EL3 control register has priority over other traps.
    // The IMPLEMENTATION DEFINED priority may be different for each case.
    func EL3SDDUndefPriority() => boolean
    begin
        return EL3SDDUndef() && ImpDefBool(“EL3 trap priority when SDD == ‘1’”);
    end;

</div>
