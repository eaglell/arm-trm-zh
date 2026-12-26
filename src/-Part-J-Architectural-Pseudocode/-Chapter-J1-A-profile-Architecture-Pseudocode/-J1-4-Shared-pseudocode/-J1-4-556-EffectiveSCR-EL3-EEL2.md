##### ​J1.4.556 EffectiveSCR_EL3_EEL2

##### J1.4.556 EffectiveSCR_EL3_EEL2

<div>

    // EffectiveSCR_EL3_EEL2()
    // =======================
    // Returns the Effective value of SCR_EL3().EEL2.
    readonly func EffectiveSCR_EL3_EEL2() => bit
    begin
        assert IsFeatureImplemented(FEAT_SEL2);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().EEL2;
    end;

</div>
