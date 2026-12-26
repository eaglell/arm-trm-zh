##### ​J1.2.616 EffectiveDIT

##### J1.2.616 EffectiveDIT

<div>

    // EffectiveDIT()
    // ==============
    // Returns the Effective value of PSTATE.DIT.
    readonly func EffectiveDIT() => bit
    begin
        if !IsFeatureImplemented(FEAT_FDIT) then
            return PSTATE.DIT;
        end;
        if (PSTATE.EL == EL0 &&
              ((!ELIsInHost(EL0) && IsSCTLR2EL1Enabled() && SCTLR2_EL1().FDIT == ‘1’) ||
               ( ELIsInHost(EL0) && IsSCTLR2EL2Enabled() && SCTLR2_EL2().FDIT == ‘1’))) then
            return ‘1’;
        end;
        if (((PSTATE.EL == EL0 && !ELIsInHost(EL0)) || PSTATE.EL == EL1) &&
              IsHCRXEL2Enabled() && HCRX_EL2().FDIT == ‘1’) then
            return ‘1’;
        end;
        if PSTATE.EL != EL3 && SCR2_EL3().FDIT == ‘1’ then
            return ‘1’;
        end;
        return PSTATE.DIT;
    end;

</div>
