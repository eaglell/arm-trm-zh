##### ​J1.4.558 EffectiveSCR_EL3_EnDSE

##### J1.4.558 EffectiveSCR_EL3_EnDSE

<div>

    // EffectiveSCR_EL3_EnDSE()
    // ========================
    // Returns the Effective value of SCR_EL3().EnDSE.
    readonly func EffectiveSCR_EL3_EnDSE() => bit
    begin
        assert IsFeatureImplemented(FEAT_E3DSE);
        assert !ELUsingAArch32(EL3);
        if EffectiveSCR_EL3_EA() == ‘0’ && EffectiveSCR_EL3_TMEA() == ‘0’ then return ‘0’; end;
        return SCR_EL3().EnDSE;
    end;

</div>
