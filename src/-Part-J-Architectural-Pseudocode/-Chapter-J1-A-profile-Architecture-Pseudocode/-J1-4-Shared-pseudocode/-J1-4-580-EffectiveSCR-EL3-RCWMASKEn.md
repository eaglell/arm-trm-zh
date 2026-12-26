##### ​J1.4.580
EffectiveSCR_EL3_RCWMASKEn

##### J1.4.580 EffectiveSCR_EL3_RCWMASKEn

<div>

    // EffectiveSCR_EL3_RCWMASKEn()
    // ============================
    // Returns the Effective value of SCR_EL3().RCWMASKEn.
    readonly func EffectiveSCR_EL3_RCWMASKEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_THE);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().RCWMASKEn;
    end;

</div>
