##### ​J1.2.767 AArch64_S1DCacheEnabled

##### J1.2.767 AArch64_S1DCacheEnabled

<div>

    // AArch64_S1DCacheEnabled()
    // =========================
    // Determine cacheability of stage 1 data accesses
    readonly func AArch64_S1DCacheEnabled(regime : Regime) => boolean
    begin
        case regime of
            when Regime_EL3  => return SCTLR_EL3().C == ‘1’;
            when Regime_EL2  => return SCTLR_EL2().C == ‘1’;
            when Regime_EL20 => return SCTLR_EL2().C == ‘1’;
            when Regime_EL10 => return SCTLR_EL1().C == ‘1’;
        end;
    end;

</div>
