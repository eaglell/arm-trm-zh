##### ​J1.4.29
ExternalNoninvasiveDebugAllowed

##### J1.4.29 ExternalNoninvasiveDebugAllowed

<div>

    // ExternalNoninvasiveDebugAllowed()
    // =================================
    // Returns TRUE if Trace and PC Sample-based Profiling are allowed
    func ExternalNoninvasiveDebugAllowed() => boolean
    begin
        return ExternalNoninvasiveDebugAllowed(PSTATE.EL);
    end;
    // ExternalNoninvasiveDebugAllowed()
    // =================================
    func ExternalNoninvasiveDebugAllowed(el : bits(2)) => boolean
    begin
        if !ExternalNoninvasiveDebugEnabled() then return FALSE; end;
        let ss : SecurityState = SecurityStateAtEL(el);
        if ((ELUsingAArch32(EL3) || ELUsingAArch32(EL1)) && el == EL0 &&
            ss == SS_Secure && SDER().SUNIDEN == ‘1’) then
            return TRUE;
        end;
        case ss of
            when SS_NonSecure => return TRUE;
            when SS_Secure    => return ExternalSecureNoninvasiveDebugEnabled();
            when SS_Realm     => return ExternalRealmNoninvasiveDebugEnabled();
            when SS_Root      => return ExternalRootNoninvasiveDebugEnabled();
        end;
    end;

</div>
