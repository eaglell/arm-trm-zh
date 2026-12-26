##### ​J1.3.250 AArch32_S1DCacheEnabled

##### J1.3.250 AArch32_S1DCacheEnabled

<div>

    // AArch32_S1DCacheEnabled()
    // =========================
    // Determine cacheability of stage 1 data accesses
    func AArch32_S1DCacheEnabled(regime : Regime) => boolean
    begin
        case regime of
            when Regime_EL30 =>
                return SCTLR_S().C == ‘1’;
            when Regime_EL2 =>
                return HSCTLR().C == ‘1’;
            when Regime_EL10 =>
                return (if HaveEL(EL3) && ELUsingAArch32(EL3) then SCTLR_NS().C else SCTLR().C) == ‘1’;
        end;
    end;

</div>
