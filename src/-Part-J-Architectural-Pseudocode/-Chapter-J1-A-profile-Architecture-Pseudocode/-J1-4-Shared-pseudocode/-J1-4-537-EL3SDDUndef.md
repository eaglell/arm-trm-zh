##### ​J1.4.537 EL3SDDUndef

##### J1.4.537 EL3SDDUndef

<div>

    // EL3SDDUndef()
    // =============
    // Returns TRUE if in Debug state and EDSCR.SDD is set.
    func EL3SDDUndef() => boolean
    begin
        if Halted() && EDSCR().SDD == ‘1’ then
            assert (PSTATE.EL != EL3  &&
                      (IsFeatureImplemented(FEAT_RME) || CurrentSecurityState() != SS_Secure));
            return TRUE;
        else
            return FALSE;
        end;
    end;

</div>
