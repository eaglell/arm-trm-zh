##### ​J1.2.431 EffectiveHCRX_EL2_EnSDERR

##### J1.2.431 EffectiveHCRX_EL2_EnSDERR

<div>

    // EffectiveHCRX_EL2_EnSDERR()
    // ===========================
    // Return the Effective value of HCRX_EL2().EnSDERR
    func EffectiveHCRX_EL2_EnSDERR() => bit
    begin
        if !IsHCRXEL2Enabled() then return ‘0’; end;
        if ELIsInHost(EL0) then return ‘0’; end;
         if (IsFeatureImplemented(FEAT_ANERR) && GetADERRErrorMode() == ErrSignalMode_TiedToPeer &&
               HCRX_EL2().[EnSDERR, EnSNERR] == ‘10’) then
            return ‘0’;
        end;
        return HCRX_EL2().EnSDERR;
    end;

</div>
