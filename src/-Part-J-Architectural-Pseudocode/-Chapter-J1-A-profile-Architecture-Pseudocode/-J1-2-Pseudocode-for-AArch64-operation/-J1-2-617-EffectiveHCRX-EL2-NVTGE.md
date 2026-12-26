##### ​J1.2.617 EffectiveHCRX_EL2_NVTGE

##### J1.2.617 EffectiveHCRX_EL2_NVTGE

<div>

    // EffectiveHCRX_EL2_NVTGE()
    // =========================
    // Returns the Effective value of HCRX_EL2.NVTGE.
    readonly func EffectiveHCRX_EL2_NVTGE() => bit
    begin
        if !IsFeatureImplemented(FEAT_NV3) then
            return ‘0’;
        end;
        if HaveEL(EL3) && SCR2_EL3().NV3En == ‘0’ then
            return ‘0’;
        end;
        if EffectiveHCR_EL2_NVx() != ‘101’ then
            return ‘0’;
        end;
        if !IsHCRXEL2Enabled() then
            return ‘0’;
        end;
        return HCRX_EL2().NVTGE;
    end;

</div>
