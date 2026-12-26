##### ​J1.4.401 AlignmentEnforced

##### J1.4.401 AlignmentEnforced

<div>

    // AlignmentEnforced()
    // ===================
    // For the active translation regime, determine if alignment is required by all accesses
    func AlignmentEnforced() => boolean
    begin
        let regime : Regime = TranslationRegime(PSTATE.EL);
        var A : bit;
        case regime of
            when Regime_EL30 => A = SCTLR().A;
            when Regime_EL3  => A = SCTLR_EL3().A;
            when Regime_EL2  => A = if ELUsingAArch32(EL2) then HSCTLR().A else SCTLR_EL2().A;
            when Regime_EL20 => A = SCTLR_EL2().A;
            when Regime_EL10 => A = if ELUsingAArch32(EL1) then SCTLR().A  else SCTLR_EL1().A;
            otherwise        => unreachable;
        end;
        return A == ‘1’;
    end;

</div>
