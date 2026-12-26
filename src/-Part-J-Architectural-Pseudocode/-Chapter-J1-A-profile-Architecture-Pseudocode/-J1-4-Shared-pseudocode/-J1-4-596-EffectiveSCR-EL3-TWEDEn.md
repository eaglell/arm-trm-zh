##### ​J1.4.596 EffectiveSCR_EL3_TWEDEn

##### J1.4.596 EffectiveSCR_EL3_TWEDEn

<div>

    // EffectiveSCR_EL3_TWEDEn()
    // =========================
    // Returns the Effective value of SCR_EL3().TWEDEn.
    readonly func EffectiveSCR_EL3_TWEDEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_TWED);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TWEDEn;
    end;

</div>
