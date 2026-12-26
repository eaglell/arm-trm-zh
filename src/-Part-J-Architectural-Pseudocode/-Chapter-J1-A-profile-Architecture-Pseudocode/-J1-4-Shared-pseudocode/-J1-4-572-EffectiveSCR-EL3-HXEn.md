##### ​J1.4.572 EffectiveSCR_EL3_HXEn

##### J1.4.572 EffectiveSCR_EL3_HXEn

<div>

    // EffectiveSCR_EL3_HXEn()
    // =======================
    // Returns the Effective value of SCR_EL3().HXEn.
    readonly func EffectiveSCR_EL3_HXEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_HCX);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().HXEn;
    end;

</div>
