##### ​J1.4.574 EffectiveSCR_EL3_MECEn

##### J1.4.574 EffectiveSCR_EL3_MECEn

<div>

    // EffectiveSCR_EL3_MECEn()
    // ========================
    // Returns the Effective value of SCR_EL3().MECEn.
    readonly func EffectiveSCR_EL3_MECEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_MEC);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().MECEn;
    end;

</div>
