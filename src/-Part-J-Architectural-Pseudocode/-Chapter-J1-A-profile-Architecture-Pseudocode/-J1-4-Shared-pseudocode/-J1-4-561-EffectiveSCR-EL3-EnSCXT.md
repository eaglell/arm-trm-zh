##### ​J1.4.561 EffectiveSCR_EL3_EnSCXT

##### J1.4.561 EffectiveSCR_EL3_EnSCXT

<div>

    // EffectiveSCR_EL3_EnSCXT()
    // =========================
    // Returns the Effective value of SCR_EL3().EnSCXT.
    readonly func EffectiveSCR_EL3_EnSCXT() => bit
    begin
        assert IsFeatureImplemented(FEAT_CSV2_2) || IsFeatureImplemented(FEAT_CSV2_1p2);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().EnSCXT;
    end;

</div>
