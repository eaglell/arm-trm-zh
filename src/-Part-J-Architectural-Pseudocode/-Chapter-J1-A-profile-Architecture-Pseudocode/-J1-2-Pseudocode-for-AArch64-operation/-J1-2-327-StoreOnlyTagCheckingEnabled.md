##### ​J1.2.327
StoreOnlyTagCheckingEnabled

##### J1.2.327 StoreOnlyTagCheckingEnabled

<div>

    // StoreOnlyTagCheckingEnabled()
    // =============================
    // Returns TRUE if loads executed at the given Exception level are Tag unchecked.
    readonly func StoreOnlyTagCheckingEnabled(el : bits(2)) => boolean
    begin
        assert IsFeatureImplemented(FEAT_MTE_STORE_ONLY);
        var tcso : bit;
        case el of
            when EL0 =>
                if !ELIsInHost(el) then
                    tcso = SCTLR_EL1().TCSO0;
                else
                    tcso = SCTLR_EL2().TCSO0;
                end;
            when EL1 =>
                tcso = SCTLR_EL1().TCSO;
            when EL2 =>
                tcso = SCTLR_EL2().TCSO;
            otherwise =>
                tcso = SCTLR_EL3().TCSO;
        end;
        return tcso == ‘1’;
    end;

</div>
