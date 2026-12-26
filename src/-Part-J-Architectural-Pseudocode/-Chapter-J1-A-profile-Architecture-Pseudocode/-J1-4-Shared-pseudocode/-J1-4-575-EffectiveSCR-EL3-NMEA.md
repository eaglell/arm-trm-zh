##### ​J1.4.575 EffectiveSCR_EL3_NMEA

##### J1.4.575 EffectiveSCR_EL3_NMEA

<div>

    // EffectiveSCR_EL3_NMEA()
    // =======================
    // Returns the Effective value of SCR_EL3().NMEA.
    readonly func EffectiveSCR_EL3_NMEA() => bit
    begin
        assert IsFeatureImplemented(FEAT_DoubleFault);
        if !HaveEL(EL3) then return ‘0’; end;
        assert !ELUsingAArch32(EL3);
        if !IsFeatureImplemented(FEAT_DoubleFault2) && EffectiveSCR_EL3_EA() == ‘0’ then
            return ‘0’;
        end;
        return SCR_EL3().NMEA;
    end;

</div>
