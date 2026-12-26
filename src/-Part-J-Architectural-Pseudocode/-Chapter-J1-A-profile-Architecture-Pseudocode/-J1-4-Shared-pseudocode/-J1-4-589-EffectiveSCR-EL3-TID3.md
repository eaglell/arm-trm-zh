##### ​J1.4.589 EffectiveSCR_EL3_TID3

##### J1.4.589 EffectiveSCR_EL3_TID3

<div>

    // EffectiveSCR_EL3_TID3()
    // =======================
    // Returns the Effective value of SCR_EL3().TID3.
    readonly func EffectiveSCR_EL3_TID3() => bit
    begin
        assert IsFeatureImplemented(FEAT_IDTE3);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TID3;
    end;

</div>
