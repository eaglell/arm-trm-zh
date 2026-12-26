##### ​J1.2.772 AArch64_S1Enabled

##### J1.2.772 AArch64_S1Enabled

<div>

    // AArch64_S1Enabled()
    // ===================
    // Determine if stage 1 is enabled for the access type for this translation regime
    readonly func AArch64_S1Enabled(regime : Regime, acctype : AccessType) => boolean
    begin
        if acctype == AccessType_TRBE && EffectiveTRBLIMITR_EL1_nVM()  == ‘1’ then
            return FALSE;
        end;
        if acctype == AccessType_SPE && EffectivePMBLIMITR_EL1_nVM() == ‘1’ then
            return FALSE;
        end;
        case regime of
            when Regime_EL3 =>
                return SCTLR_EL3().M == ‘1’;
            when Regime_EL2 =>
                return SCTLR_EL2().M == ‘1’;
            when Regime_EL20 =>
                return SCTLR_EL2().M == ‘1’;
            when Regime_EL10 =>
                return ((!EL2Enabled() || EffectiveHCR_EL2_DC()::HCR_EL2().TGE == ‘00’) &&
                          SCTLR_EL1().M == ‘1’);
        end;
    end;

</div>
