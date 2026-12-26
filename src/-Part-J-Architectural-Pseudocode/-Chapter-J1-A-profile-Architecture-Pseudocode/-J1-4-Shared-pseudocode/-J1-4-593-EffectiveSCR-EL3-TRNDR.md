##### ​J1.4.593 EffectiveSCR_EL3_TRNDR

##### J1.4.593 EffectiveSCR_EL3_TRNDR

<div>

    // EffectiveSCR_EL3_TRNDR()
    // ========================
    // Returns the Effective value of SCR_EL3().TRNDR.
    readonly func EffectiveSCR_EL3_TRNDR() => bit
    begin
        assert IsFeatureImplemented(FEAT_RNG_TRAP);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TRNDR;
    end;

</div>
