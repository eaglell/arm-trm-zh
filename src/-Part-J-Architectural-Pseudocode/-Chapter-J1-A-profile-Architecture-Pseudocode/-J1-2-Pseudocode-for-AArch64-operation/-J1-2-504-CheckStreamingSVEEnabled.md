##### ​J1.2.504 CheckStreamingSVEEnabled

##### J1.2.504 CheckStreamingSVEEnabled

<div>

    // CheckStreamingSVEEnabled()
    // ==========================
    func CheckStreamingSVEEnabled()
    begin
        CheckSMEEnabled();
        if PSTATE.SM == ‘0’ then
            SMEAccessTrap(SMEExceptionType_NotStreaming, PSTATE.EL);
        end;
    end;

</div>
