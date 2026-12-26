##### ​J1.4.584 EffectiveSCR_EL3_SMD

##### J1.4.584 EffectiveSCR_EL3_SMD

<div>

    // EffectiveSCR_EL3_SMD()
    // ======================
    // Returns the Effective value of SCR_EL3().SMD.
    readonly func EffectiveSCR_EL3_SMD() => bit
    begin
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().SMD;
    end;

</div>
