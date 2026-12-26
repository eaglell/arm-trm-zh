##### ​J1.4.590 EffectiveSCR_EL3_TID5

##### J1.4.590 EffectiveSCR_EL3_TID5

<div>

    // EffectiveSCR_EL3_TID5()
    // =======================
    // Returns the Effective value of SCR_EL3().TID5.
    readonly func EffectiveSCR_EL3_TID5() => bit
    begin
        assert IsFeatureImplemented(FEAT_IDTE3);
        assert IsFeatureImplemented(FEAT_MTE2);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TID5;
    end;

</div>
