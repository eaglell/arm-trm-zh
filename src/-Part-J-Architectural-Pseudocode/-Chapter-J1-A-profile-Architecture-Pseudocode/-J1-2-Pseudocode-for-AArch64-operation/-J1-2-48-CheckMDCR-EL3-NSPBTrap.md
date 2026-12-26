##### ​J1.2.48 CheckMDCR_EL3_NSPBTrap

##### J1.2.48 CheckMDCR_EL3_NSPBTrap

<div>

    // CheckMDCR_EL3_NSPBTrap()
    // ========================
    // Check if the register access is trappable by MDCR_EL3.[NSPBE, NSPB]
    func CheckMDCR_EL3_NSPBTrap() => boolean
    begin
        var state_bits : bits(3);
        var reserved : boolean;
        (state_bits, reserved) = EffectiveMDCR_EL3_NSPB();
        return ((reserved && ConstrainUnpredictableBool(Unpredictable_RESERVEDNSxB_Trap)) ||
                 state_bits[0] == ‘0’ || state_bits[1] != EffectiveSCR_EL3_NS() ||
                 (IsFeatureImplemented(FEAT_RME) && state_bits[2] != EffectiveSCR_EL3_NSE()));
    end;

</div>
