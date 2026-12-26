##### ​J1.4.863 TranslationRegime

##### J1.4.863 TranslationRegime

<div>

    // TranslationRegime()
    // ===================
    // Select the translation regime given the target EL and PE state
    readonly func TranslationRegime(el : bits(2)) => Regime
    begin
        if el == EL3 then
            return if ELUsingAArch32(EL3) then Regime_EL30 else Regime_EL3;
        elsif el == EL2 then
            return if ELIsInHost(EL2) then Regime_EL20 else Regime_EL2;
        elsif el == EL1 then
            return Regime_EL10;
        elsif el == EL0 then
            if CurrentSecurityState() == SS_Secure && ELUsingAArch32(EL3) then
                return Regime_EL30;
            elsif ELIsInHost(EL0) then
                return Regime_EL20;
            else
                return Regime_EL10;
            end;
        else
            unreachable;
        end;
    end;

</div>
