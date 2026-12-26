##### ​J1.4.167 EffectiveNMEA

##### J1.4.167 EffectiveNMEA

<div>

    // EffectiveNMEA()
    // ===============
    // Returns the Effective value of SCR_EL3.NMEA or SCTLR2_ELx.NMEA.
    func EffectiveNMEA(el : bits(2)) => bit
    begin
        if IsFeatureImplemented(FEAT_DoubleFault2) then
            if el == EL3 && !ELUsingAArch32(EL3) then
                return EffectiveSCR_EL3_NMEA();
            elsif (el == EL2 || (el == EL0 && ELIsInHost(el))) && !ELUsingAArch32(EL2) then
                return (if IsSCTLR2EL2Enabled() then SCTLR2_EL2().NMEA else ‘0’);
            elsif (el == EL1 || (el == EL0 && !ELIsInHost(el))) && !ELUsingAArch32(EL1) then
                return (if IsSCTLR2EL1Enabled() then SCTLR2_EL1().NMEA else ‘0’);
            else
                return ‘0’;
            end;
        end;
        if IsFeatureImplemented(FEAT_DoubleFault) && el == EL3 && !ELUsingAArch32(EL3) then
            return EffectiveSCR_EL3_NMEA();
        else
            return ‘0’;
        end;
    end;

</div>
