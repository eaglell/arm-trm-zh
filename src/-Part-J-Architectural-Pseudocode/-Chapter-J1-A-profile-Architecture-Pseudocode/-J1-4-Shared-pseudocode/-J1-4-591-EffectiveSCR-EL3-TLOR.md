##### ​J1.4.591 EffectiveSCR_EL3_TLOR

##### J1.4.591 EffectiveSCR_EL3_TLOR

<div>

    // EffectiveSCR_EL3_TLOR()
    // =======================
    // Returns the Effective value of SCR_EL3().TLOR.
    readonly func EffectiveSCR_EL3_TLOR() => bit
    begin
        assert IsFeatureImplemented(FEAT_LOR);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TLOR;
    end;

</div>
