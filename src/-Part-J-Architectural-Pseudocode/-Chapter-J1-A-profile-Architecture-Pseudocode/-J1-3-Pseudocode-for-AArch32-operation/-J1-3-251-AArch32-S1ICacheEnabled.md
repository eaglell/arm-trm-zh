##### ​J1.3.251 AArch32_S1ICacheEnabled

##### J1.3.251 AArch32_S1ICacheEnabled

<div>

    // AArch32_S1ICacheEnabled()
    // =========================
    // Determine cacheability of stage 1 instruction fetches
    func AArch32_S1ICacheEnabled(regime : Regime) => boolean
    begin
        case regime of
            when Regime_EL30 =>
                return SCTLR_S().I == ‘1’;
            when Regime_EL2 =>
                return HSCTLR().I == ‘1’;
            when Regime_EL10 =>
                return (if HaveEL(EL3) && ELUsingAArch32(EL3) then SCTLR_NS().I else SCTLR().I) == ‘1’;
        end;
    end;

</div>
