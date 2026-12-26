##### ​J1.4.683 IsCurrentSecurityState

##### J1.4.683 IsCurrentSecurityState

<div>

    // IsCurrentSecurityState()
    // ========================
    // Returns TRUE if the current Security state matches
    // the given Security state, and FALSE otherwise.
    func IsCurrentSecurityState(ss : SecurityState) => boolean
    begin
        return CurrentSecurityState() == ss;
    end;

</div>
