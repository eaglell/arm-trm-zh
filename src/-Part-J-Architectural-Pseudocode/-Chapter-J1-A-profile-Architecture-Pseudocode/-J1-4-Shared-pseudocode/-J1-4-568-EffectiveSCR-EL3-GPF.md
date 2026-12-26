##### ​J1.4.568 EffectiveSCR_EL3_GPF

##### J1.4.568 EffectiveSCR_EL3_GPF

<div>

    // EffectiveSCR_EL3_GPF()
    // ======================
    // Returns the Effective value of SCR_EL3().GPF.
    readonly func EffectiveSCR_EL3_GPF() => bit
    begin
        assert IsFeatureImplemented(FEAT_RME);
        if !HaveEL(EL3) then return ‘0’; end;
        return SCR_EL3().GPF;
    end;

</div>
