##### ​J1.4.585 EffectiveSCR_EL3_SRMASKEn

##### J1.4.585 EffectiveSCR_EL3_SRMASKEn

<div>

    // EffectiveSCR_EL3_SRMASKEn()
    // ===========================
    // Returns the Effective value of SCR_EL3().SRMASKEn.
    readonly func EffectiveSCR_EL3_SRMASKEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_SRMASK);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().SRMASKEn;
    end;

</div>
