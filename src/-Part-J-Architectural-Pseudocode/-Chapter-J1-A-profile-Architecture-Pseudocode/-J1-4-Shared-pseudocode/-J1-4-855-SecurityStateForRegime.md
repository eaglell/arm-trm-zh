##### ​J1.4.855 SecurityStateForRegime

##### J1.4.855 SecurityStateForRegime

<div>

    // SecurityStateForRegime()
    // ========================
    // Return the Security State of the given translation regime
    func SecurityStateForRegime(regime : Regime) => SecurityState
    begin
        case regime of
            when Regime_EL3  => return SecurityStateAtEL(EL3);
            when Regime_EL30 => return SS_Secure; // A32 EL3 is always Secure
            when Regime_EL2  => return SecurityStateAtEL(EL2);
            when Regime_EL20 => return SecurityStateAtEL(EL2);
            when Regime_EL10 => return SecurityStateAtEL(EL1);
        end;
    end;

</div>
