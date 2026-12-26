##### ​J1.4.562 EffectiveSCR_EL3_EnTP2

##### J1.4.562 EffectiveSCR_EL3_EnTP2

<div>

    // EffectiveSCR_EL3_EnTP2()
    // ========================
    // Returns the Effective value of SCR_EL3().EnTP2.
    readonly func EffectiveSCR_EL3_EnTP2() => bit
    begin
        assert IsFeatureImplemented(FEAT_SME);
        if !HaveEL(EL3) then return ‘1’; end;
        return SCR_EL3().EnTP2;
    end;

</div>
