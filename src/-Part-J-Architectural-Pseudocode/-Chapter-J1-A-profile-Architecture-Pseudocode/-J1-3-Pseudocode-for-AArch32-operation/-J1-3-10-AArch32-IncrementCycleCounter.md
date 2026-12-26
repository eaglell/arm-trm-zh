##### ​J1.3.10
AArch32_IncrementCycleCounter

##### J1.3.10 AArch32_IncrementCycleCounter

<div>

    // AArch32_IncrementCycleCounter()
    // ===============================
    // Increment the cycle counter and possibly set overflow bits.
    func AArch32_IncrementCycleCounter()
    begin
        if !CountPMUEvents(CYCLE_COUNTER_ID) then return; end;
        var d : bit = PMCR().D;   // Check divide-by-64
        var lc : bit = PMCR().LC;
        // Effective value of ‘D’ bit is 0 when Effective value of LC is ‘1’
        if lc == ‘1’ then d = ‘0’; end;
        if d == ‘1’ && !HasElapsed64Cycles() then return; end;
        let old_value : integer = UInt(PMCCNTR());
        let new_value : integer = old_value + 1;
        PMCCNTR() = new_value[63:0];
        let ovflw : integer{} = if lc == ‘1’ then 64 else 32;
        if old_value[64:ovflw] != new_value[64:ovflw] then
            PMOVSSET().C = ‘1’;
        end;
        return;
    end;

</div>
