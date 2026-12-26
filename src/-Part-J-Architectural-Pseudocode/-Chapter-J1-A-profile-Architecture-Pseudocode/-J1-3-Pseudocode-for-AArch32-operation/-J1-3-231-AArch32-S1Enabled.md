##### ​J1.3.231 AArch32_S1Enabled

##### J1.3.231 AArch32_S1Enabled

<div>

    // AArch32_S1Enabled()
    // ===================
    // Returns whether stage 1 translation is enabled for the active translation regime
    func AArch32_S1Enabled(regime : Regime, ss : SecurityState) => boolean
    begin
        if regime == Regime_EL2 then
            return HSCTLR().M == ‘1’;
        elsif regime == Regime_EL30 then
            return SCTLR_S().M == ‘1’;
        elsif !AArch32_EL2Enabled(ss) then
            return (if HaveEL(EL3) && ELUsingAArch32(EL3) then SCTLR_NS().M else SCTLR().M) == ‘1’;
        elsif ELStateUsingAArch32(EL2, ss == SS_Secure) then
            if HaveEL(EL3) && ELUsingAArch32(EL3) then
                return HCR().[TGE, DC] == ‘00’ && SCTLR_NS().M == ‘1’;
            else
                return HCR().[TGE, DC] == ‘00’ && SCTLR().M == ‘1’;
            end;
        else
            return (EL2Enabled() && HCR_EL2().TGE::EffectiveHCR_EL2_DC() == ‘00’ && SCTLR().M == ‘1’);
        end;
    end;

</div>
