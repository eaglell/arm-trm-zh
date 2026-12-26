##### ​J1.4.595 EffectiveSCR_EL3_TWEDEL

##### J1.4.595 EffectiveSCR_EL3_TWEDEL

<div>

    // EffectiveSCR_EL3_TWEDEL()
    // =========================
    // Returns the Effective value of SCR_EL3().TWEDEL.
    readonly func EffectiveSCR_EL3_TWEDEL() => bits(4)
    begin
        assert IsFeatureImplemented(FEAT_TWED);
        if !HaveEL(EL3) then return ‘0000’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TWEDEL;
    end;

</div>
