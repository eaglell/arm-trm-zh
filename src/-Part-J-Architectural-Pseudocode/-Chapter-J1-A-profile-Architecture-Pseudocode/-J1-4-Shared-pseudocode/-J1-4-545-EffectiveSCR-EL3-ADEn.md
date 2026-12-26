##### ​J1.4.545 EffectiveSCR_EL3_ADEn

##### J1.4.545 EffectiveSCR_EL3_ADEn

<div>

    // EffectiveSCR_EL3_ADEn()
    // =======================
    // Returns the Effective value of SCR_EL3().ADEn.
    readonly func EffectiveSCR_EL3_ADEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_LS64_ACCDATA);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().ADEn;
    end;

</div>
