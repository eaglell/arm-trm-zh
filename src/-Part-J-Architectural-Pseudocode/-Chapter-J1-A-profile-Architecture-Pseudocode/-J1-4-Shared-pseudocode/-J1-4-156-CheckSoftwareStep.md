##### ​J1.4.156 CheckSoftwareStep

##### J1.4.156 CheckSoftwareStep

<div>

    // CheckSoftwareStep()
    // ===================
    // Take a Software Step exception if in the active-pending state
    func CheckSoftwareStep()
    begin
        // Other self-hosted debug functions will call AArch32_GenerateDebugExceptions() if called from
        // AArch32 state. However, because Software Step is only active when the debug target Exception
        // level is using AArch64, CheckSoftwareStep only calls AArch64_GenerateDebugExceptions().
        let step_enabled : boolean = (!ELUsingAArch32(DebugTarget()) &&
                                      AArch64_GenerateDebugExceptions() &&
                                      MDSCR_EL1().SS == ‘1’);
        let active_pending : boolean = step_enabled && PSTATE.SS == ‘0’;   // active-pending
        if active_pending then
            AArch64_SoftwareStepException();
        end;
        ShouldAdvanceSS = TRUE;
        return;
    end;

</div>
