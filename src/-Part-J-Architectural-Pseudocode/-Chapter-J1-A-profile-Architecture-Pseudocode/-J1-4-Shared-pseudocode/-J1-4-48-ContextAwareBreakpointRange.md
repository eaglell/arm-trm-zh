##### ​J1.4.48
ContextAwareBreakpointRange

##### J1.4.48 ContextAwareBreakpointRange

<div>

    // ContextAwareBreakpointRange()
    // =============================
    // Returns two numbers indicating the index of the first and last context-aware breakpoint.
    func ContextAwareBreakpointRange() => (integer, integer)
    begin
        let c : integer = NUM_CTX_CMPs;
        assert INDEX_MAX_CTX_CMP < NUM_BREAKPOINTS;
        // If c <= 16, INDEX_MAX_CTX_CMP must be <= 15
        // If c > 16, INDEX_MAX_CTX_CMP must equal c - 1
        // In all cases, INDEX_MAX_CTX_CMP must be >= c - 1
        assert INDEX_MAX_CTX_CMP >= c - 1;
        assert ((c <= 16 && INDEX_MAX_CTX_CMP <= 15) ||
                (c > 16 && INDEX_MAX_CTX_CMP == c - 1));
        return (((INDEX_MAX_CTX_CMP - c) + 1), INDEX_MAX_CTX_CMP);
    end;

</div>
