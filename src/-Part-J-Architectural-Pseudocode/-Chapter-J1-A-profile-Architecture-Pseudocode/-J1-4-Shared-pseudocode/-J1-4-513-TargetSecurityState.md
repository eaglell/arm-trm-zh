##### ​J1.4.513 TargetSecurityState

##### J1.4.513 TargetSecurityState

<div>

    // TargetSecurityState()
    // =====================
    // Decode the target security state for the prediction context.
    func TargetSecurityState(NS : bit, NSE : bit) => SecurityState
    begin
        let curr_ss : SecurityState =  SecurityStateAtEL(PSTATE.EL);
        if curr_ss == SS_NonSecure then
            return SS_NonSecure;
        elsif curr_ss == SS_Secure then
            case NS of
                when ‘0’ => return SS_Secure;
                when ‘1’ => return SS_NonSecure;
            end;
        elsif IsFeatureImplemented(FEAT_RME) then
            if curr_ss == SS_Root then
                case NSE::NS of
                    when ‘00’ => return SS_Secure;
                    when ‘01’ => return SS_NonSecure;
                    when ‘11’ => return SS_Realm;
                    when ‘10’ => return SS_Root;
                end;
            elsif curr_ss == SS_Realm then
                return SS_Realm;
            end;
        end;
        unreachable;
    end;

</div>
