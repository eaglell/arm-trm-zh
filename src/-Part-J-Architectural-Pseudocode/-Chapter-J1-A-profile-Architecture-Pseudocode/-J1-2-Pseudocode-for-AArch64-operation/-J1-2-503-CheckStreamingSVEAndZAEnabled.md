##### ​J1.2.503
CheckStreamingSVEAndZAEnabled

##### J1.2.503 CheckStreamingSVEAndZAEnabled

<div>

    // CheckStreamingSVEAndZAEnabled()
    // ===============================
    func CheckStreamingSVEAndZAEnabled()
    begin
        CheckStreamingSVEEnabled();
        if PSTATE.ZA == ‘0’ then
            SMEAccessTrap(SMEExceptionType_InactiveZA, PSTATE.EL);
        end;
    end;

</div>
