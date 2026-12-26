##### ​J1.4.164 EffectiveHCRX_EL2_TMEA

##### J1.4.164 EffectiveHCRX_EL2_TMEA

<div>

    // EffectiveHCRX_EL2_TMEA()
    // ========================
    // Return the Effective value of HCRX_EL2.TMEA.
    readonly func EffectiveHCRX_EL2_TMEA() => bit
    begin
        if (IsFeatureImplemented(FEAT_DoubleFault2) && EL2Enabled() &&
              !ELUsingAArch32(EL2) && IsHCRXEL2Enabled()) then
            return HCRX_EL2().TMEA;
        else
            return ‘0’;
        end;
    end;

</div>
