##### ​J1.4.565 EffectiveSCR_EL3_FIEN

##### J1.4.565 EffectiveSCR_EL3_FIEN

<div>

    // EffectiveSCR_EL3_FIEN()
    // =======================
    // Returns the Effective value of SCR_EL3().FIEN.
    readonly func EffectiveSCR_EL3_FIEN() => bit
    begin
        assert IsFeatureImplemented(FEAT_RASv1p1);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().FIEN;
    end;

</div>
