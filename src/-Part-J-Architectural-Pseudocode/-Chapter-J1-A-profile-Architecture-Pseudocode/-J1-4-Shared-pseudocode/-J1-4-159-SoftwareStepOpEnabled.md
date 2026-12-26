##### ​J1.4.159 SoftwareStepOpEnabled

##### J1.4.159 SoftwareStepOpEnabled

<div>

    // SoftwareStepOpEnabled()
    // =======================
    // Returns a boolean indicating if execution from MDSTEPOP_EL1 is enabled.
    func SoftwareStepOpEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_STEP2) || UsingAArch32() then
            return FALSE;
        end;
        let stepop_enabled : boolean = (MDSCR_EL1().EnSTEPOP == ‘1’ &&
                                        (!HaveEL(EL3) || MDCR_EL3().EnSTEPOP == ‘1’) &&
                                        (!EL2Enabled() || MDCR_EL2().EnSTEPOP == ‘1’));
        if !stepop_enabled then
            return FALSE;
        end;
        let step_enabled : boolean = AArch64_GenerateDebugExceptions() && MDSCR_EL1().SS == ‘1’;
        let active_not_pending : boolean = step_enabled && PSTATE.SS == ‘1’;
        return active_not_pending;
    end;

</div>
