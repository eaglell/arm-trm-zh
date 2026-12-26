##### ​J1.4.554 EffectiveSCR_EL3_EASE

##### J1.4.554 EffectiveSCR_EL3_EASE

<div>

    // EffectiveSCR_EL3_EASE()
    // =======================
    // Returns the Effective value of SCR_EL3().EASE.
    readonly func EffectiveSCR_EL3_EASE() => bit
    begin
        assert IsFeatureImplemented(FEAT_DoubleFault);
        assert HaveEL(EL3);
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().EASE;
    end;

</div>
