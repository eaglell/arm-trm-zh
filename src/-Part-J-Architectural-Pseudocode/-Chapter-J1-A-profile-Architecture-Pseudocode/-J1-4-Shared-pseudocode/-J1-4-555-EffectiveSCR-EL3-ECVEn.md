##### ​J1.4.555 EffectiveSCR_EL3_ECVEn

##### J1.4.555 EffectiveSCR_EL3_ECVEn

<div>

    // EffectiveSCR_EL3_ECVEn()
    // ========================
    // Returns the Effective value of SCR_EL3().ECVEn.
    readonly func EffectiveSCR_EL3_ECVEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_ECV_POFF);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().ECVEn;
    end;

</div>
