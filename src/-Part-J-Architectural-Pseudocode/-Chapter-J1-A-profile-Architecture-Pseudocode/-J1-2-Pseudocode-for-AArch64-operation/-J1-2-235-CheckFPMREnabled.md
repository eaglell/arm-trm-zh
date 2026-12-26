##### ​J1.2.235 CheckFPMREnabled

##### J1.2.235 CheckFPMREnabled

<div>

    // CheckFPMREnabled()
    // ==================
    // Check for Undefined instruction exception on indirect FPMR accesses.
    func CheckFPMREnabled()
    begin
        assert IsFeatureImplemented(FEAT_FPMR);
        if PSTATE.EL == EL0 then
            if !IsInHost() then
                if SCTLR_EL1().EnFPM == ‘0’ then Undefined(); end;
            else
                if SCTLR_EL2().EnFPM == ‘0’ then Undefined(); end;
            end;
        end;
        if PSTATE.EL IN {EL0, EL1} && EL2Enabled() && !IsInHost() then
            if !IsHCRXEL2Enabled() || HCRX_EL2().EnFPM == ‘0’ then Undefined(); end;
        end;
        if PSTATE.EL != EL3 && HaveEL(EL3) then
            if SCR_EL3().EnFPM == ‘0’ then Undefined(); end;
        end;
    end;

</div>
