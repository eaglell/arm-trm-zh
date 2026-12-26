##### ​J1.4.665 CurrentSecurityState

##### J1.4.665 CurrentSecurityState

<div>

    // CurrentSecurityState()
    // ======================
    // Returns the effective security state at the exception level based off current settings.
    readonly func CurrentSecurityState() => SecurityState
    begin
        return SecurityStateAtEL(PSTATE.EL);
    end;

</div>
