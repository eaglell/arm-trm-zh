##### ​J1.2.439
IsDeviceMemoryReadErrorSynchronous

##### J1.2.439 IsDeviceMemoryReadErrorSynchronous

<div>

    // IsDeviceMemoryReadErrorSynchronous()
    // ====================================
    // Returns TRUE when the Device memory read is synchronous in the current Exception level.
    func IsDeviceMemoryReadErrorSynchronous(accdesc : AccessDescriptor, desc : AddressDescriptor)
                                               => boolean
    begin
        if !IsFeatureImplemented(FEAT_ADERR) || !CheckEnADERRApplies(accdesc) then
            return ImpDefBool(“Device read error sync when EnADERR not implemented or does not apply”);
        end;
        case S1TranslationRegime(accdesc.el) of
            when EL3 =>
                if ((!IsFeatureImplemented(FEAT_ANERR) ||
                     GetADERRErrorMode() != ErrSignalMode_TiedToPeer ||
                     SCTLR2_EL3().EnANERR == ‘0’) && SCTLR2_EL3().EnADERR == ‘0’) then
                    return TRUE;
                end;
            when EL2 =>
                if !IsSCTLR2EL2Enabled() then
                    if ImpDefBool(“SCTLR2_ELx.EnADERR resets to 0 at highest ELx”) then
                        return TRUE;
                    end;
                elsif ((!IsFeatureImplemented(FEAT_ANERR) ||
                        GetADERRErrorMode() != ErrSignalMode_TiedToPeer ||
                        SCTLR2_EL2().EnANERR == ‘0’) && SCTLR2_EL2().EnADERR == ‘0’) then
                    return TRUE;
                end;
            when EL1 =>
                if EffectiveHCRX_EL2_EnSDERR() == ‘1’ then
                    return TRUE;
                end;
                if !IsSCTLR2EL1Enabled() then
                    if ImpDefBool(“SCTLR2_ELx.EnADERR resets to 0 at highest ELx”) then
                        return TRUE;
                    end;
                elsif ((!IsFeatureImplemented(FEAT_ANERR) ||
                        GetADERRErrorMode() != ErrSignalMode_TiedToPeer ||
                        SCTLR2_EL1().EnANERR == ‘0’) &&
                       SCTLR2_EL1().EnADERR == ‘0’) then
                    return TRUE;
                end;
            otherwise =>
                unreachable;
        end;
        return ImpDefBool(“Device read error sync when the Effective value of EnADERR is 1”);
    end;

</div>
