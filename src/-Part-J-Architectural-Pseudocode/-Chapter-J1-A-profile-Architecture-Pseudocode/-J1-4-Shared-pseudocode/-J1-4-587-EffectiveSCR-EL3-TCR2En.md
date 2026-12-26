##### ​J1.4.587 EffectiveSCR_EL3_TCR2En

##### J1.4.587 EffectiveSCR_EL3_TCR2En

<div>

    // EffectiveSCR_EL3_TCR2En()
    // =========================
    // Returns the Effective value of SCR_EL3().TCR2En.
    readonly func EffectiveSCR_EL3_TCR2En() => bit
    begin
        assert IsFeatureImplemented(FEAT_TCR2);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TCR2En;
    end;

</div>
