##### ​J1.2.338 CheckMOPSEnabled

##### J1.2.338 CheckMOPSEnabled

<div>

    // CheckMOPSEnabled()
    // ==================
    // Check for EL0 and EL1 access to the CPY* and SET* instructions.
    func CheckMOPSEnabled()
    begin
        if (PSTATE.EL IN {EL0, EL1} && EL2Enabled() && !ELIsInHost(EL0) &&
            (!IsHCRXEL2Enabled() || HCRX_EL2().MSCEn == ‘0’)) then
            Undefined();
        end;
        if PSTATE.EL == EL0 && !IsInHost() && SCTLR_EL1().MSCEn == ‘0’ then
            Undefined();
        end;
        if PSTATE.EL == EL0 && IsInHost() && SCTLR_EL2().MSCEn == ‘0’ then
            Undefined();
        end;
    end;

</div>
