##### ​J1.2.499 CheckSMEAndZAEnabled

##### J1.2.499 CheckSMEAndZAEnabled

<div>

    // CheckSMEAndZAEnabled()
    // ======================
    func CheckSMEAndZAEnabled()
    begin
        CheckSMEEnabled();
        if PSTATE.ZA == ‘0’ then
            SMEAccessTrap(SMEExceptionType_InactiveZA, PSTATE.EL);
        end;
    end;

</div>
