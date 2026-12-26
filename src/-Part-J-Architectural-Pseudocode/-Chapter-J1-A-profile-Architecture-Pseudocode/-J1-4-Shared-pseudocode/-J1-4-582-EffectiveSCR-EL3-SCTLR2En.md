##### ​J1.4.582 EffectiveSCR_EL3_SCTLR2En

##### J1.4.582 EffectiveSCR_EL3_SCTLR2En

<div>

    // EffectiveSCR_EL3_SCTLR2En()
    // ===========================
    // Returns the Effective value of SCR_EL3().SCTLR2En.
    readonly func EffectiveSCR_EL3_SCTLR2En() => bit
    begin
        assert IsFeatureImplemented(FEAT_SCTLR2);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().SCTLR2En;
    end;

</div>
