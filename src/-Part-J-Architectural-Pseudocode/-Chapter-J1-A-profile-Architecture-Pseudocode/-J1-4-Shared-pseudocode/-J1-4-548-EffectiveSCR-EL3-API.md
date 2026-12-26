##### ​J1.4.548 EffectiveSCR_EL3_API

##### J1.4.548 EffectiveSCR_EL3_API

<div>

    // EffectiveSCR_EL3_API()
    // ======================
    // Returns the Effective value of SCR_EL3().API.
    readonly func EffectiveSCR_EL3_API() => bit
    begin
        assert IsFeatureImplemented(FEAT_PAuth);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().API;
    end;

</div>
