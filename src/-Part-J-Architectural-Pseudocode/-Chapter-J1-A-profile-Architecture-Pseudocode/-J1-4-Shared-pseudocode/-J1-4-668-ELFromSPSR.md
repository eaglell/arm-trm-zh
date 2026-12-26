##### ​J1.4.668 ELFromSPSR

##### J1.4.668 ELFromSPSR

<div>

    // ELFromSPSR()
    // ============
    // Convert an SPSR value encoding to an Exception level.
    // Returns (valid,EL):
    //   ‘valid’ is TRUE if ‘spsr[4:0]’ encodes a valid mode for the current state.
    //   ‘EL’    is the Exception level decoded from ‘spsr’.
    readonly func ELFromSPSR{N}(spsr : bits(N)) => (boolean, bits(2))
    begin
        var el : bits(2);
        var valid : boolean;
        if spsr[4] == ‘0’ then      // AArch64 state
            el = spsr[3:2];
            if (!Halted() && !Restarting() && spsr[3:2] == ‘10’ && PSTATE.EL == EL1 &&
                  EffectiveHCRX_EL2_NVTGE() == ‘1’) then
                el = EL1;
            end;
            let effective_nse_ns : bits(2) = EffectiveSCR_EL3_NSE() :: EffectiveSCR_EL3_NS();
            if !HaveAArch64() then
                valid = FALSE;      // No AArch64 support
            elsif !HaveEL(el) then
                valid = FALSE;      // Exception level not implemented
            elsif spsr[1] == ‘1’ then
                valid = FALSE;      // M[1] must be 0
            elsif el == EL0 && spsr[0] == ‘1’ then
                valid = FALSE;      // for EL0, M[0] must be 0
            elsif IsFeatureImplemented(FEAT_RME) && el != EL3 && effective_nse_ns == ‘10’ then
                valid = FALSE;      // Only EL3 valid in Root state
            elsif el == EL2 && HaveEL(EL3) && !IsSecureEL2Enabled() && EffectiveSCR_EL3_NS() == ‘0’ then
                valid = FALSE;      // Unless Secure EL2 is enabled, EL2 valid only in Non-secure state
            else
                valid = TRUE;
            end;
        elsif HaveAArch32() then    // AArch32 state
            (valid, el) = ELFromM32(spsr[4:0]);
        else
            valid = FALSE;
        end;
        if !valid then el = ARBITRARY : bits(2); end;
        return (valid, el);
    end;

</div>
