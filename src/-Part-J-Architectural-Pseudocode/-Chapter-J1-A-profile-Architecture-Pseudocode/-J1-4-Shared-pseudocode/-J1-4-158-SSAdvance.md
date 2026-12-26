##### ​J1.4.158 SSAdvance

##### J1.4.158 SSAdvance

<div>

    // SSAdvance()
    // ===========
    // Advance the Software Step state machine.
    func SSAdvance()
    begin
        // A simpler implementation of this function just clears PSTATE.SS to zero regardless of the
        // current Software Step state machine. However, this check is made to illustrate that the
        // PE only needs to consider advancing the state machine from the active-not-pending
        // state.
        if !ShouldAdvanceSS then return; end;
        let target : bits(2) = DebugTarget();
        let step_enabled : boolean = !ELUsingAArch32(target) && MDSCR_EL1().SS == ‘1’;
        let active_not_pending : boolean = step_enabled && PSTATE.SS == ‘1’;
        if active_not_pending then PSTATE.SS = ‘0’; end;
        ShouldAdvanceSS = FALSE;
        return;
    end;

</div>
