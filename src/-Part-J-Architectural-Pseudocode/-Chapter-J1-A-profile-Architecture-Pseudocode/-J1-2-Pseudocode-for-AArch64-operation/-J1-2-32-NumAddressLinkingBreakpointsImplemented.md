##### ​J1.2.32
NumAddressLinkingBreakpointsImplemented

##### J1.2.32 NumAddressLinkingBreakpointsImplemented

<div>

    // NumAddressLinkingBreakpointsImplemented()
    // =========================================
    // Returns the number of breakpoints that support being configured as Address matching breakpoint
    // with linking enabled, as described by ID_AA64DFR1_EL1().ABL_CMPs.
    func NumAddressLinkingBreakpointsImplemented() => integer
    begin
        if !IsFeatureImplemented(FEAT_ABLE) then
            return 0;
        else
            return NUM_ABL_CMPs;
        end;
    end;

</div>
