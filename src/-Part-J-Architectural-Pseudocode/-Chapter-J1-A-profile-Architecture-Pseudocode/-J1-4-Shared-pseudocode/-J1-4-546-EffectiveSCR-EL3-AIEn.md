##### ​J1.4.546 EffectiveSCR_EL3_AIEn

##### J1.4.546 EffectiveSCR_EL3_AIEn

<div>

    // EffectiveSCR_EL3_AIEn()
    // =======================
    // Returns the Effective value of SCR_EL3().AIEn.
    readonly func EffectiveSCR_EL3_AIEn() => bit
    begin
        assert IsFeatureImplemented(FEAT_AIE);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().AIEn;
    end;

</div>
