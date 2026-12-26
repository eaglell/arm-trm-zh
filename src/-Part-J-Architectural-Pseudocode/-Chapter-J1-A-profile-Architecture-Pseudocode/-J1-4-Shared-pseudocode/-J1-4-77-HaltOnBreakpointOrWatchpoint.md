##### ​J1.4.77
HaltOnBreakpointOrWatchpoint

##### J1.4.77 HaltOnBreakpointOrWatchpoint

<div>

    // HaltOnBreakpointOrWatchpoint()
    // ==============================
    // Returns TRUE if the Breakpoint and Watchpoint debug events should be considered for Debug
    // state entry, FALSE if they should be considered for a debug exception.
    func HaltOnBreakpointOrWatchpoint() => boolean
    begin
        return HaltingAllowed() && EDSCR().HDE == ‘1’ && OSLSR_EL1().OSLK == ‘0’;
    end;

</div>
