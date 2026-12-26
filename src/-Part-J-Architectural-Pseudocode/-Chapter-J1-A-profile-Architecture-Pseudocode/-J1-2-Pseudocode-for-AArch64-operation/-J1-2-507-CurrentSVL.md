##### ​J1.2.507 CurrentSVL

##### J1.2.507 CurrentSVL

<div>

    // CurrentSVL
    // ==========
    // Streaming SVL
    readonly func CurrentSVL() => VecLen
    begin
        var vl : integer;
        if PSTATE.EL == EL1 || (PSTATE.EL == EL0 && !IsInHost()) then
            vl = UInt(SMCR_EL1().LEN);
        end;
        if PSTATE.EL == EL2 || (PSTATE.EL == EL0 && IsInHost()) then
            vl = UInt(SMCR_EL2().LEN);
        elsif PSTATE.EL IN {EL0, EL1} && EL2Enabled() then
            vl = Min(vl, UInt(SMCR_EL2().LEN));
        end;
        if PSTATE.EL == EL3 then
            vl = UInt(SMCR_EL3().LEN);
        elsif HaveEL(EL3) then
            vl = Min(vl, UInt(SMCR_EL3().LEN));
        end;
        return ImplementedSMEVectorLength((vl + 1) * 128);
    end;

</div>
