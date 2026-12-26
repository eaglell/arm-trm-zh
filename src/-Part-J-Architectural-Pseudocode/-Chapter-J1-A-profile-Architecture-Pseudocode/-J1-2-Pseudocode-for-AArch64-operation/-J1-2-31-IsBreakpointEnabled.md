##### ​J1.2.31 IsBreakpointEnabled

##### J1.2.31 IsBreakpointEnabled

<div>

    // IsBreakpointEnabled()
    // =====================
    // Returns TRUE if the effective value of DBGBCR_EL1(n).E is ‘1’, and FALSE otherwise.
    func IsBreakpointEnabled(n : integer) => boolean
    begin
        if (n > 15 &&
              ((!HaltOnBreakpointOrWatchpoint() && !SelfHostedExtendedBPWPEnabled()) ||
              (HaltOnBreakpointOrWatchpoint() && EDSCR2().EHBWE == ‘0’))) then
            return FALSE;
        end;
        return DBGBCR_EL1(n).E == ‘1’;
    end;

</div>
