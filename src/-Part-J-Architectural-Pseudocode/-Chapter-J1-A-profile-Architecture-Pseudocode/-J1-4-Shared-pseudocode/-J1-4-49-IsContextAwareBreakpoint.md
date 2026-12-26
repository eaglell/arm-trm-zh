##### ​J1.4.49 IsContextAwareBreakpoint

##### J1.4.49 IsContextAwareBreakpoint

<div>

    // IsContextAwareBreakpoint()
    // ==========================
    // Returns TRUE if DBGBCR_EL1[n] is a context-aware breakpoint.
    func IsContextAwareBreakpoint(n : integer) => boolean
    begin
        let (lower, upper) : (integer, integer) = ContextAwareBreakpointRange();
        return n >= lower && n <= upper;
    end;

</div>
