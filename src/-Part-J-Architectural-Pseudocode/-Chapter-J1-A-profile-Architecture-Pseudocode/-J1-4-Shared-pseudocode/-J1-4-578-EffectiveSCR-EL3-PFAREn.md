##### ​J1.4.578 EffectiveSCR_EL3_PFAREn

##### J1.4.578 EffectiveSCR_EL3_PFAREn

<div>

    // EffectiveSCR_EL3_PFAREn()
    // =========================
    // Returns the Effective value of SCR_EL3().PFAREn.
    readonly func EffectiveSCR_EL3_PFAREn() => bit
    begin
        assert IsFeatureImplemented(FEAT_PFAR);
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().PFAREn;
    end;

</div>
