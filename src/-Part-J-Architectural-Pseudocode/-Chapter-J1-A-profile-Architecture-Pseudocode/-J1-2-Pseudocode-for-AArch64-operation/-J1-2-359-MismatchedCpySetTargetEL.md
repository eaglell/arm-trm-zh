##### ​J1.2.359 MismatchedCpySetTargetEL

##### J1.2.359 MismatchedCpySetTargetEL

<div>

    // MismatchedCpySetTargetEL()
    // ==========================
    // Return the target exception level for an Exception_MemCpyMemSet.
    func MismatchedCpySetTargetEL() => bits(2)
    begin
        var target_el : bits(2);
        if UInt(PSTATE.EL) > UInt(EL1) then
            target_el = PSTATE.EL;
        elsif PSTATE.EL == EL0 && EL2Enabled() && HCR_EL2().TGE == ‘1’ then
            target_el = EL2;
        elsif (PSTATE.EL == EL1 && EL2Enabled() &&
            IsHCRXEL2Enabled() && HCRX_EL2().MCE2 == ‘1’) then
            target_el = EL2;
        else
            target_el = EL1;
        end;
        return target_el;
    end;

</div>
