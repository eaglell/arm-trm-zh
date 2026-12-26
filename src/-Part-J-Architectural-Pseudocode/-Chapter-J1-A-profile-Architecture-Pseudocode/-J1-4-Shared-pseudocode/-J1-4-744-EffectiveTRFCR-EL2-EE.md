##### ​J1.4.744 EffectiveTRFCR_EL2_EE

##### J1.4.744 EffectiveTRFCR_EL2_EE

<div>

    // EffectiveTRFCR_EL2_EE()
    // =======================
    // Return the Effective value of TRFCR_EL2.EE.
    func EffectiveTRFCR_EL2_EE() => bits(2)
    begin
        if !IsFeatureImplemented(FEAT_TRBE_EXC) then
            return ‘00’;
        end;
        if HaveEL(EL3) && MDCR_EL3().TRBEE == ‘00’ then
            return ‘00’;
        end;
        let check_el2 : boolean = (HaveEL(EL2) && (EffectiveSCR_EL3_NS() == ‘1’ ||
                                                      IsSecureEL2Enabled()));
        return if check_el2 then TRFCR_EL2().EE else ‘01’;
    end;

</div>
