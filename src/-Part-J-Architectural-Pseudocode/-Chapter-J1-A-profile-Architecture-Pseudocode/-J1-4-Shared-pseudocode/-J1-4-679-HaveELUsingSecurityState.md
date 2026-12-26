##### ​J1.4.679 HaveELUsingSecurityState

##### J1.4.679 HaveELUsingSecurityState

<div>

    // HaveELUsingSecurityState()
    // ==========================
    // Returns TRUE if Exception level ‘el’ with Security state ‘ss’ is supported, FALSE otherwise.
    readonly func HaveELUsingSecurityState(el : bits(2), ss : SecurityState) => boolean
    begin
        if !HaveEL(el) then
            return FALSE;
        end;
        case el of
            when EL3 =>
                if IsFeatureImplemented(FEAT_RME) then
                    return ss == SS_Root;
                end;
                return ss == SS_Secure;
            when EL2 =>
                case ss of
                    when SS_Realm     => return IsFeatureImplemented(FEAT_RME);
                    when SS_NonSecure => return !SecureOnlyImplementation();
                    when SS_Secure    => return IsFeatureImplemented(FEAT_SEL2);
                    otherwise         => return FALSE;
                end;
            when EL1 =>
                case ss of
                    when SS_Realm     => return IsFeatureImplemented(FEAT_RME);
                    when SS_NonSecure => return !SecureOnlyImplementation();
                    when SS_Secure    => return IsFeatureImplemented(FEAT_Secure) && HaveAArch64();
                    otherwise         => return FALSE;
                end;
            when EL0 =>
                case ss of
                    when SS_Realm     => return IsFeatureImplemented(FEAT_RME);
                    when SS_NonSecure => return !SecureOnlyImplementation();
                    when SS_Secure    => return IsFeatureImplemented(FEAT_Secure);
                    otherwise         => return FALSE;
                end;
            otherwise =>
                unreachable;
        end;
    end;

</div>
