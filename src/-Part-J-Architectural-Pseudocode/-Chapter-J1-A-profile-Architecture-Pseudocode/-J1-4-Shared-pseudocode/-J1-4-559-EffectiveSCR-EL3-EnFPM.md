##### ​J1.4.559 EffectiveSCR_EL3_EnFPM

##### J1.4.559 EffectiveSCR_EL3_EnFPM

<div>

    // EffectiveSCR_EL3_EnFPM()
    // ========================
    // Returns the Effective value of SCR_EL3().EnFPM.
    readonly func EffectiveSCR_EL3_EnFPM() => bit
    begin
        assert IsFeatureImplemented(FEAT_FPMR);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().EnFPM;
    end;

</div>
