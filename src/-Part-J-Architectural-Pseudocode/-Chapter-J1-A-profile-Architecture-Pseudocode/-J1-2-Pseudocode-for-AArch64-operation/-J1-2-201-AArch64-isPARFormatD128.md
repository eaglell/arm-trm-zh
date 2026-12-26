##### ​J1.2.201 AArch64_isPARFormatD128

##### J1.2.201 AArch64_isPARFormatD128

<div>

    // AArch64_isPARFormatD128()
    // =========================
    // Check if last stage of translation uses VMSAv9-128.
    // Last stage of translation is stage 2 if enabled, else it is stage 1.
    func AArch64_isPARFormatD128(regime : Regime, is_ATS1Ex : boolean) => boolean
    begin
        var isPARFormatD128 : boolean;
        // Regime_EL2 does not support VMSAv9-128
        if regime == Regime_EL2 || !IsFeatureImplemented(FEAT_D128) then
            isPARFormatD128 = FALSE;
        else
            isPARFormatD128 = FALSE;
            case regime of
                when Regime_EL3 =>
                    isPARFormatD128 = TCR_EL3().D128 == ‘1’;
                when Regime_EL20 =>
                    isPARFormatD128 = IsTCR2EL2Enabled() && TCR2_EL2().D128 == ‘1’;
                when Regime_EL10 =>
                    if is_ATS1Ex || !EL2Enabled() || HCR_EL2().VM::EffectiveHCR_EL2_DC() == ‘00’ then
                        isPARFormatD128 = IsTCR2EL1Enabled() && TCR2_EL1().D128 == ‘1’;
                    else
                        isPARFormatD128 = VTCR_EL2().D128 == ‘1’;
                    end;
            end;
        end;
        return isPARFormatD128;
    end;

</div>
