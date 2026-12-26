##### ​J1.4.694 SecurityStateAtEL

##### J1.4.694 SecurityStateAtEL

<div>

    // SecurityStateAtEL()
    // ===================
    // Returns the effective security state at the exception level based off current settings.
    readonly func SecurityStateAtEL(EL : bits(2)) => SecurityState
    begin
        if IsFeatureImplemented(FEAT_RME) then
            if EL == EL3 then return SS_Root; end;
            let effective_nse_ns : bits(2) = EffectiveSCR_EL3_NSE() :: EffectiveSCR_EL3_NS();
            case effective_nse_ns of
                when ‘00’ =>
                    if IsFeatureImplemented(FEAT_SEL2) then
                        return SS_Secure;
                    else
                        unreachable;
                    end;
                when ‘01’ =>
                    return SS_NonSecure;
                when ‘11’ =>
                    return SS_Realm;
                otherwise =>
                    unreachable;
            end;
        end;
        if !HaveEL(EL3) then
            if SecureOnlyImplementation() then
                return SS_Secure;
            else
                return SS_NonSecure;
            end;
        elsif EL == EL3 then
            return SS_Secure;
        else
            // For EL2 call only when EL2 is enabled in current security state
            assert EL != EL2 || EL2Enabled();
            if !ELUsingAArch32(EL3) then
                return if EffectiveSCR_EL3_NS() == ‘1’ then SS_NonSecure else SS_Secure;
            else
                return if SCR().NS == ‘1’ then SS_NonSecure else SS_Secure;
            end;
        end;
    end;

</div>
