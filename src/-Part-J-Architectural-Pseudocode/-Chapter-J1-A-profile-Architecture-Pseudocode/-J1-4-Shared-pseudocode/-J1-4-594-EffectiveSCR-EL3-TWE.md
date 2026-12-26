##### ​J1.4.594 EffectiveSCR_EL3_TWE

##### J1.4.594 EffectiveSCR_EL3_TWE

<div>

    // EffectiveSCR_EL3_TWE()
    // ======================
    // Returns the Effective value of SCR_EL3().TWE.
    readonly func EffectiveSCR_EL3_TWE() => bit
    begin
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TWE;
    end;

</div>
