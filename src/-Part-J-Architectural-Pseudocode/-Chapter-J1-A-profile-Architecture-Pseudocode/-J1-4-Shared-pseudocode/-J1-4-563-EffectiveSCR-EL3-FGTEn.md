##### ​J1.4.563 EffectiveSCR_EL3_FGTEn

##### J1.4.563 EffectiveSCR_EL3_FGTEn

<div>

    // EffectiveSCR_EL3_FGTEn()
    // ========================
    // Returns the Effective value of SCR_EL3().FGTEn.
    readonly func EffectiveSCR_EL3_FGTEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_FGT);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().FGTEn;
    end;

</div>
