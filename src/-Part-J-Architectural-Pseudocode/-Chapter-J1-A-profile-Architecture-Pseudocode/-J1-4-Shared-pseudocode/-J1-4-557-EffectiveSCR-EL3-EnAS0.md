##### ​J1.4.557 EffectiveSCR_EL3_EnAS0

##### J1.4.557 EffectiveSCR_EL3_EnAS0

<div>

    // EffectiveSCR_EL3_EnAS0()
    // ========================
    // Returns the Effective value of SCR_EL3().EnAS0.
    readonly func EffectiveSCR_EL3_EnAS0() => bit
    begin
        assert IsFeatureImplemented(FEAT_LS64_ACCDATA);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().EnAS0;
    end;

</div>
