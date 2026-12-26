##### ​J1.4.583 EffectiveSCR_EL3_SIF

##### J1.4.583 EffectiveSCR_EL3_SIF

<div>

    // EffectiveSCR_EL3_SIF()
    // ======================
    // Returns the Effective value of SCR_EL3().SIF.
    readonly func EffectiveSCR_EL3_SIF() => bit
    begin
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        if IsFeatureImplemented(FEAT_RME) && !IsFeatureImplemented(FEAT_SEL2) then
            return ‘0’;
        end;
        return SCR_EL3().SIF;
    end;

</div>
