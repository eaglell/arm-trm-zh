##### ​J1.4.551 EffectiveSCR_EL3_D128En

##### J1.4.551 EffectiveSCR_EL3_D128En

<div>

    // EffectiveSCR_EL3_D128En()
    // =========================
    // Returns the Effective value of SCR_EL3().D128En.
    readonly func EffectiveSCR_EL3_D128En() => bit
    begin
        assert IsFeatureImplemented(FEAT_D128);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().D128En;
    end;

</div>
