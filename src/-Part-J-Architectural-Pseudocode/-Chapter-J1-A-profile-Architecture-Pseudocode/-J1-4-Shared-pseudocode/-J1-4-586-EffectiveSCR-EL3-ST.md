##### ​J1.4.586 EffectiveSCR_EL3_ST

##### J1.4.586 EffectiveSCR_EL3_ST

<div>

    // EffectiveSCR_EL3_ST()
    // =====================
    // Returns the Effective value of SCR_EL3().ST.
    readonly func EffectiveSCR_EL3_ST() => bit
    begin
        if !HaveEL(EL3) then return ‘1’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().ST;
    end;

</div>
