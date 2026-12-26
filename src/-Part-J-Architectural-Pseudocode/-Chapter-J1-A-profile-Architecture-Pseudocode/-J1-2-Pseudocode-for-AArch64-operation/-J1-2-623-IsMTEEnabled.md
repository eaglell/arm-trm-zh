##### ​J1.2.623 IsMTEEnabled

##### J1.2.623 IsMTEEnabled

<div>

    // IsMTEEnabled()
    // ==============
    // Returns TRUE if the currently selected MTE mechanism is enabled, and FALSE otherwise.
    readonly func IsMTEEnabled(el : bits(2)) => boolean
    begin
        if !IsFeatureImplemented(FEAT_MTE2) then
            return FALSE;
        end;
        if HaveEL(EL3) && SCR_EL3().ATA == ‘0’ && el IN {EL0, EL1, EL2} then
            return FALSE;
        end;
        if EL2Enabled() && !ELIsInHost(EL0) && HCR_EL2().ATA == ‘0’ && el IN {EL0, EL1} then
            return FALSE;
        end;
        case TranslationRegime(el) of
            when Regime_EL3 =>
                return SCTLR_EL3().ATA == ‘1’;
            when Regime_EL2 =>
                return SCTLR_EL2().ATA == ‘1’;
            when Regime_EL20 =>
                return if el == EL0 then SCTLR_EL2().ATA0 == ‘1’ else SCTLR_EL2().ATA == ‘1’;
            when Regime_EL10 =>
                return if el == EL0 then SCTLR_EL1().ATA0 == ‘1’ else SCTLR_EL1().ATA == ‘1’;
            otherwise =>
                unreachable;
        end;
    end;

</div>
