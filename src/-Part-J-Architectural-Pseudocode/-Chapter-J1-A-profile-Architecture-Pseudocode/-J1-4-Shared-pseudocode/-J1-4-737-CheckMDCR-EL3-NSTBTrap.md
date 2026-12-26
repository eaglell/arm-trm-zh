##### ​J1.4.737 CheckMDCR_EL3_NSTBTrap

##### J1.4.737 CheckMDCR_EL3_NSTBTrap

<div>

    // CheckMDCR_EL3_NSTBTrap()
    // ========================
    // Check if the register access is trappable by MDCR_EL3.[NSTBE, NSTB]
    func CheckMDCR_EL3_NSTBTrap() => boolean
    begin
        var state_bits : bits(3);
        var reserved   : boolean;
        (state_bits, reserved) = EffectiveMDCR_EL3_NSTB();
        return ((reserved && ConstrainUnpredictableBool(Unpredictable_RESERVEDNSxB_Trap)) ||
                 state_bits[0] == ‘0’ || state_bits[1] != EffectiveSCR_EL3_NS() ||
                 (IsFeatureImplemented(FEAT_RME) && state_bits[2] != EffectiveSCR_EL3_NSE()));
    end;

</div>
