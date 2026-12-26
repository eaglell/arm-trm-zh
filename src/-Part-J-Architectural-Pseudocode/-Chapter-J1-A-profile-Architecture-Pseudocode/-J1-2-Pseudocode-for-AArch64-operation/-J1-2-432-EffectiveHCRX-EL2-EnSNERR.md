##### ​J1.2.432 EffectiveHCRX_EL2_EnSNERR

##### J1.2.432 EffectiveHCRX_EL2_EnSNERR

<div>

    // EffectiveHCRX_EL2_EnSNERR()
    // ===========================
    // Return the Effective value of HCRX_EL2().EnSNERR
    func EffectiveHCRX_EL2_EnSNERR() => bit
    begin
        if !IsHCRXEL2Enabled() then return ‘0’; end;
        if ELIsInHost(EL0) then return ‘0’; end;
        if (IsFeatureImplemented(FEAT_ADERR) && GetADERRErrorMode() == ErrSignalMode_TiedToPeer &&
              HCRX_EL2().[EnSDERR, EnSNERR] == ‘01’) then
            return ‘0’;
        end;
        return HCRX_EL2().EnSNERR;
    end;

</div>
