##### ​J1.4.493 GenMPAMCurEL

##### J1.4.493 GenMPAMCurEL

<div>

    // GenMPAMCurEL()
    // ==============
    // Returns MPAMinfo for the current EL and security state.
    // May be called if MPAM is not implemented (but in an version that supports
    // MPAM), MPAM is disabled, or in AArch32_  In AArch32, convert the mode to
    // EL if can and use that to drive MPAM information generation.  If mode
    // cannot be converted, MPAM is not implemented, or MPAM is disabled return
    // default MPAM information for the current security state.
    func GenMPAMCurEL(acctype : AccessType) => MPAMinfo
    begin
        return GenMPAMAtEL(acctype, PSTATE.EL);
    end;

</div>
