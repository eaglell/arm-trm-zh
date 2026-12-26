##### ​J1.4.550 EffectiveSCR_EL3_ATA

##### J1.4.550 EffectiveSCR_EL3_ATA

<div>

    // EffectiveSCR_EL3_ATA()
    // ======================
    // Returns the Effective value of SCR_EL3().ATA.
    readonly func EffectiveSCR_EL3_ATA() => bit
    begin
        assert IsFeatureImplemented(FEAT_MTE2);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().ATA;
    end;

</div>
