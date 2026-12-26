##### ​J1.2.611 BTypeCompatible_PAC

##### J1.2.611 BTypeCompatible_PAC

<div>

    // BTypeCompatible_PAC()
    // =====================
    // Returns TRUE if PACIxSP or PACIxSPPC instructions are implicitly compatible with PSTATE.BTYPE,
    // FALSE otherwise.
    func BTypeCompatible_PAC(pacinst : PACInstType) => boolean
    begin
        // For only PACIxSP instructions, check if BTI behavior should be disabled
        if IsFeatureImplemented(FEAT_PAuth_EnhCtl) && pacinst == PACIxSP then
            var btd : bit;
            case PSTATE.EL of
                when EL0 =>
                    if ELIsInHost(EL0) then
                        btd = if IsSCTLR2EL2Enabled() then SCTLR2_EL2().BTD0 else ‘0’;
                    else
                        btd = if IsSCTLR2EL1Enabled() then SCTLR2_EL1().BTD0 else ‘0’;
                    end;
                when EL1 =>
                    btd = if IsSCTLR2EL1Enabled() then SCTLR2_EL1().BTD else ‘0’;
                when EL2 =>
                    btd = if IsSCTLR2EL2Enabled() then SCTLR2_EL2().BTD else ‘0’;
                when EL3 =>
                    btd = SCTLR2_EL3().BTD;
            end;
            // When BTI compatibility is disabled,
            // these instructions are not compatible when PSTATE.BTYPE is non-zero
            if btd == ‘1’ then return IsZero(PSTATE.BTYPE); end;
        end;
        if PSTATE.BTYPE != ‘11’ then
            return TRUE;
        else
            let index : integer = if PSTATE.EL == EL0 then 35 else 36;
            return SCTLR_ELx()[index] == ‘0’;
        end;
    end;

</div>
