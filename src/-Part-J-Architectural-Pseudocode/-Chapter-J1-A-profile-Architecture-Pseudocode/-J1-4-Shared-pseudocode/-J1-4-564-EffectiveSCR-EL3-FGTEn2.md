##### ​J1.4.564 EffectiveSCR_EL3_FGTEn2

##### J1.4.564 EffectiveSCR_EL3_FGTEn2

<div>

    // EffectiveSCR_EL3_FGTEn2()
    // =========================
    // Returns the Effective value of SCR_EL3().FGTEn2.
    readonly func EffectiveSCR_EL3_FGTEn2() => bit
    begin
        assert IsFeatureImplemented(FEAT_FGT2);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().FGTEn2;
    end;

</div>
