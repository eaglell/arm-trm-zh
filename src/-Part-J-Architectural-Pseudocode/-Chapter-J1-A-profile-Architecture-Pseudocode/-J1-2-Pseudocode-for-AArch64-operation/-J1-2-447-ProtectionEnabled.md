##### ​J1.2.447 ProtectionEnabled

##### J1.2.447 ProtectionEnabled

<div>

    // ProtectionEnabled()
    // ===================
    // Returns TRUE if the ProtectedBit is
    // enabled in the current Exception level.
    func ProtectionEnabled(el : bits(2)) => boolean
    begin
        assert HaveEL(el);
        let regime : bits(2) = S1TranslationRegime(el);
        assert !ELUsingAArch32(regime);
        if (!IsD128Enabled(el)) then
            case regime of
                when EL1 =>
                    return IsTCR2EL1Enabled() && TCR2_EL1().PnCH == ‘1’;
                when EL2 =>
                    return IsTCR2EL2Enabled() && TCR2_EL2().PnCH == ‘1’;
                when EL3 =>
                    return TCR_EL3().PnCH == ‘1’;
            end;
        else
            return TRUE;
        end;
        return FALSE;
    end;

</div>
