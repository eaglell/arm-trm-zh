##### ​J1.4.598 EffectiveSCR_EL3_TWI

##### J1.4.598 EffectiveSCR_EL3_TWI

<div>

    // EffectiveSCR_EL3_TWI()
    // ======================
    // Returns the Effective value of SCR_EL3().TWI.
    readonly func EffectiveSCR_EL3_TWI() => bit
    begin
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        return SCR_EL3().TWI;
    end;

</div>
