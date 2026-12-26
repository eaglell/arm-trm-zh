##### ​J1.2.290
AArch64_S1DisabledOutputMECID

##### J1.2.290 AArch64_S1DisabledOutputMECID

<div>

    // AArch64_S1DisabledOutputMECID()
    // ===============================
    // Returns the output MECID when stage 1 address translation is disabled.
    func AArch64_S1DisabledOutputMECID(walkparams : S1TTWParams, regime : Regime,
                                       paspace : PASpace) => bits(16)
    begin
        if walkparams.emec == ‘0’ then
            return DEFAULT_MECID;
        end;
        if regime == Regime_EL3 then
            return DEFAULT_MECID;
        end;
        if paspace != PAS_Realm then
            return DEFAULT_MECID;
        end;
        if EffectiveSCR_EL3_MECEn() == ‘0’ then
            return DEFAULT_MECID;
        end;
        if regime == Regime_EL10 then
            return VMECID_P_EL2().MECID;
        else
            return MECID_P0_EL2().MECID;
        end;
    end;

</div>
