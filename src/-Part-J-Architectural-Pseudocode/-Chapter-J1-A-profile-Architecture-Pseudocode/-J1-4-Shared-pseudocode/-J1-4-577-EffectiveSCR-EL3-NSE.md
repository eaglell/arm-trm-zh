##### ​J1.4.577 EffectiveSCR_EL3_NSE

##### J1.4.577 EffectiveSCR_EL3_NSE

<div>

    // EffectiveSCR_EL3_NSE()
    // ======================
    // Returns the Effective value of SCR_EL3().NSE.
    readonly func EffectiveSCR_EL3_NSE() => bit
    begin
        return if !IsFeatureImplemented(FEAT_RME) then ‘0’ else SCR_EL3().NSE;
    end;

</div>
