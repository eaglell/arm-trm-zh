##### ​J1.2.775 AArch64_S1POEnabled

##### J1.2.775 AArch64_S1POEnabled

<div>

    // AArch64_S1POEnabled()
    // =====================
    // Determine whether stage 1 privileged permission overlay is enabled
    readonly func AArch64_S1POEnabled(regime : Regime) => boolean
    begin
        if !IsFeatureImplemented(FEAT_S1POE) then
            return FALSE;
        end;
        case regime of
            when Regime_EL3  => return TCR_EL3().POE == ‘1’;
            when Regime_EL2  => return IsTCR2EL2Enabled() && TCR2_EL2().POE == ‘1’;
            when Regime_EL20 => return IsTCR2EL2Enabled() && TCR2_EL2().POE == ‘1’;
            when Regime_EL10 => return IsTCR2EL1Enabled() && TCR2_EL1().POE == ‘1’;
        end;
    end;

</div>
