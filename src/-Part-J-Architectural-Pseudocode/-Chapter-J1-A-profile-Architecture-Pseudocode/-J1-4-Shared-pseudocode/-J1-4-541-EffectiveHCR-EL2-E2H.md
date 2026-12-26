##### ​J1.4.541 EffectiveHCR_EL2_E2H

##### J1.4.541 EffectiveHCR_EL2_E2H

<div>

    // EffectiveHCR_EL2_E2H()
    // ======================
    // Returns the Effective value of HCR_EL2().E2H.
    readonly func EffectiveHCR_EL2_E2H() => bit
    begin
        if !IsFeatureImplemented(FEAT_VHE) then
            return ‘0’;
        end;
        if !IsFeatureImplemented(FEAT_E2H0) then
            return ‘1’;
        end;
        return HCR_EL2().E2H;
    end;

</div>
