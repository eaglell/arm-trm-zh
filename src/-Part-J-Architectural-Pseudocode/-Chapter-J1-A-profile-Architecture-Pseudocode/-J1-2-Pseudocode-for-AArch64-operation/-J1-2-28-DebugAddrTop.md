##### ​J1.2.28 DebugAddrTop

##### J1.2.28 DebugAddrTop

<div>

    // DebugAddrTop()
    // ==============
    // Returns the value for the top bit used in Breakpoint and Watchpoint address comparisons.
    func DebugAddrTop() => AddressSize
    begin
        if IsFeatureImplemented(FEAT_LVA3) then
            return 55;
        elsif IsFeatureImplemented(FEAT_LVA) then
            return 52;
        else
            return 48;
        end;
    end;

</div>
