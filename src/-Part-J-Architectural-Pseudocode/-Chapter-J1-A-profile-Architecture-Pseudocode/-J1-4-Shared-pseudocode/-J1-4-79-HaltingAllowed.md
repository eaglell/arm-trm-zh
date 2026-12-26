##### ​J1.4.79 HaltingAllowed

##### J1.4.79 HaltingAllowed

<div>

    // HaltingAllowed()
    // ================
    // Returns TRUE if halting is currently allowed, FALSE if halting is prohibited.
    func HaltingAllowed() => boolean
    begin
        if Halted() || DoubleLockStatus() then
            return FALSE;
        end;
        let ss : SecurityState = CurrentSecurityState();
        case ss of
            when SS_NonSecure => return ExternalInvasiveDebugEnabled();
            when SS_Secure    => return ExternalSecureInvasiveDebugEnabled();
            when SS_Root      => return ExternalRootInvasiveDebugEnabled();
            when SS_Realm     => return ExternalRealmInvasiveDebugEnabled();
        end;
    end;

</div>
