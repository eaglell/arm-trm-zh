##### ​J1.2.773 AArch64_S1ICacheEnabled

##### J1.2.773 AArch64_S1ICacheEnabled

<div>

    // AArch64_S1ICacheEnabled()
    // =========================
    // Determine cacheability of stage 1 instruction fetches
    readonly func AArch64_S1ICacheEnabled(regime : Regime) => boolean
    begin
        case regime of
            when Regime_EL3  => return SCTLR_EL3().I == ‘1’;
            when Regime_EL2  => return SCTLR_EL2().I == ‘1’;
            when Regime_EL20 => return SCTLR_EL2().I == ‘1’;
            when Regime_EL10 => return SCTLR_EL1().I == ‘1’;
        end;
    end;

</div>
