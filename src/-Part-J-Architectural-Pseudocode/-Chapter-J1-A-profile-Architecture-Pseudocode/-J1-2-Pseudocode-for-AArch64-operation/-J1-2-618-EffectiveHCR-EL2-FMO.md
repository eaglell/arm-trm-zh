##### ​J1.2.618 EffectiveHCR_EL2_FMO

##### J1.2.618 EffectiveHCR_EL2_FMO

<div>

    // EffectiveHCR_EL2_FMO()
    // ======================
    // Returns the Effective value of HCR_EL2().FMO.
    readonly func EffectiveHCR_EL2_FMO() => bit
    begin
        if (IsFeatureImplemented(FEAT_GCIE_LEGACY) && IsFeatureImplemented(FEAT_EL2) &&
              PSTATE.EL IN {EL0, EL1} && ICH_VCTLR_EL2().V3 == ‘1’) then
            return HCR_EL2().IMO;
        end;
        return HCR_EL2().FMO;
    end;

</div>
