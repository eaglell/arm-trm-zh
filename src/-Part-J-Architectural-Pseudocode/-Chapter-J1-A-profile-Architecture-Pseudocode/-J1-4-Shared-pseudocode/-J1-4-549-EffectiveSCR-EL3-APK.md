##### ​J1.4.549 EffectiveSCR_EL3_APK

##### J1.4.549 EffectiveSCR_EL3_APK

<div>

    // EffectiveSCR_EL3_APK()
    // ======================
    // Returns the Effective value of SCR_EL3().APK.
    readonly func EffectiveSCR_EL3_APK() => bit
    begin
        assert IsFeatureImplemented(FEAT_PAuth);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().APK;
    end;

</div>
