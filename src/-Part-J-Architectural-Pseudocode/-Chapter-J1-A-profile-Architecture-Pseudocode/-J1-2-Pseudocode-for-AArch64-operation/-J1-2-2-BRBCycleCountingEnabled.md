##### ​J1.2.2 BRBCycleCountingEnabled

##### J1.2.2 BRBCycleCountingEnabled

<div>

    // BRBCycleCountingEnabled()
    // =========================
    // Returns TRUE if the recording of cycle counts is allowed,
    // FALSE otherwise.
    func BRBCycleCountingEnabled() => boolean
    begin
        if HaveEL(EL2) && BRBCR_EL2().CC == ‘0’ then return FALSE; end;
        if BRBCR_EL1().CC == ‘0’ then return FALSE; end;
        return TRUE;
    end;

</div>
