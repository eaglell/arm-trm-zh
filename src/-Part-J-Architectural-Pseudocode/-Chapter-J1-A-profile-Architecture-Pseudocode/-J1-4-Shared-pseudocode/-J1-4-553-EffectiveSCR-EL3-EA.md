##### ​J1.4.553 EffectiveSCR_EL3_EA

##### J1.4.553 EffectiveSCR_EL3_EA

<div>

    // EffectiveSCR_EL3_EA()
    // =====================
    // Returns the Effective value of SCR_EL3().EA.
    readonly func EffectiveSCR_EL3_EA() => bit
    begin
        if !HaveEL(EL3) || Halted() then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().EA;
    end;

</div>
