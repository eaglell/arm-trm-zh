##### ​J1.2.126 IsWatchpointEnabled

##### J1.2.126 IsWatchpointEnabled

<div>

    // IsWatchpointEnabled()
    // =====================
    // Returns TRUE if the effective value of DBGWCR_EL1(n).E is ‘1’, and FALSE otherwise.
    func IsWatchpointEnabled(n : integer) => boolean
    begin
        if (n > 15 &&
              ((!HaltOnBreakpointOrWatchpoint() && !SelfHostedExtendedBPWPEnabled()) ||
               (HaltOnBreakpointOrWatchpoint() && EDSCR2().EHBWE == ‘0’))) then
            return FALSE;
        end;
        return DBGWCR_EL1(n).E == ‘1’;
    end;

</div>
