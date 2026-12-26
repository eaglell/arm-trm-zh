##### ​J1.2.58 EffectivePMSCR_EL2_EE

##### J1.2.58 EffectivePMSCR_EL2_EE

<div>

    // EffectivePMSCR_EL2_EE()
    // =======================
    // Return the Effective value of PMSCR_EL2.EE.
    readonly func EffectivePMSCR_EL2_EE() => bits(2)
    begin
        if !IsFeatureImplemented(FEAT_SPE_EXC) then
            return ‘00’;
        end;
        if HaveEL(EL3) && MDCR_EL3().PMSEE == ‘00’ then
            return ‘00’;
        end;
        let check_el2 : boolean = (HaveEL(EL2) &&
                                   (EffectiveSCR_EL3_NS() == ‘1’ || IsSecureEL2Enabled()));
        return if check_el2 then PMSCR_EL2().EE else ‘01’;
    end;

</div>
