##### ​J1.2.412 IsAPIAKeyEnabled

##### J1.2.412 IsAPIAKeyEnabled

<div>

    // IsAPIAKeyEnabled()
    // ==================
    // Returns TRUE if authentication using the APIAKey_EL1 key is enabled.
    // Otherwise, depending on the state of the PE, generate a trap, or return FALSE.
    func IsAPIAKeyEnabled() => boolean
    begin
        var TrapEL2 : boolean;
        var TrapEL3 : boolean;
        var Enable : bits(1);
        case PSTATE.EL of
            when EL0 =>
                let IsEL1Regime : boolean = S1TranslationRegime() == EL1;
                Enable = if IsEL1Regime then SCTLR_EL1().EnIA else SCTLR_EL2().EnIA;
                if IsFeatureImplemented(FEAT_PAuth_EnhCtl) then
                    var enia2 : bit;
                    if IsEL1Regime then
                        enia2 = if IsSCTLR2EL1Enabled() then SCTLR2_EL1().EnIA2 else ‘0’;
                    else
                        enia2 = if IsSCTLR2EL2Enabled() then SCTLR2_EL2().EnIA2 else ‘0’;
                    end;
                    Enable = Enable XOR enia2;
                end;
                TrapEL2 = EL2Enabled() && HCR_EL2().API == ‘0’ && !IsInHost();
                TrapEL3 = HaveEL(EL3) && SCR_EL3().API == ‘0’;
            when EL1 =>
                Enable  = SCTLR_EL1().EnIA;
                TrapEL2 = EL2Enabled() && HCR_EL2().API == ‘0’;
                TrapEL3 = HaveEL(EL3) && SCR_EL3().API == ‘0’;
            when EL2 =>
                Enable  = SCTLR_EL2().EnIA;
                TrapEL2 = FALSE;
                TrapEL3 = HaveEL(EL3) && SCR_EL3().API == ‘0’;
            when EL3 =>
                Enable  = SCTLR_EL3().EnIA;
                TrapEL2 = FALSE;
                TrapEL3 = FALSE;
        end;
        if Enable == ‘0’ then
            return FALSE;
        elsif TrapEL3 && EL3SDDUndefPriority() then
            Undefined();
        elsif TrapEL2 then
            TrapPACUse(EL2);
        elsif TrapEL3 then
            if EL3SDDUndef() then
                Undefined();
            else
                TrapPACUse(EL3);
            end;
        else
            return TRUE;
        end;
    end;

</div>
