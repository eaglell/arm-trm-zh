##### ​J1.4.547 EffectiveSCR_EL3_AMVOFFEN

##### J1.4.547 EffectiveSCR_EL3_AMVOFFEN

<div>

    // EffectiveSCR_EL3_AMVOFFEN()
    // ===========================
    // Returns the Effective value of SCR_EL3().AMVOFFEN.
    readonly func EffectiveSCR_EL3_AMVOFFEN() => bit
    begin
        assert IsFeatureImplemented(FEAT_AMUv1p1);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().AMVOFFEN;
    end;

</div>
