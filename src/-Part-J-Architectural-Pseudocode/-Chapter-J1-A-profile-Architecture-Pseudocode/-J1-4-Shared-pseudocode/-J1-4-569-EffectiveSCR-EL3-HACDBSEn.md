##### ​J1.4.569 EffectiveSCR_EL3_HACDBSEn

##### J1.4.569 EffectiveSCR_EL3_HACDBSEn

<div>

    // EffectiveSCR_EL3_HACDBSEn()
    // ===========================
    // Returns the Effective value of SCR_EL3().HACDBSEn.
    readonly func EffectiveSCR_EL3_HACDBSEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_HACDBS);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().HACDBSEn;
    end;

</div>
