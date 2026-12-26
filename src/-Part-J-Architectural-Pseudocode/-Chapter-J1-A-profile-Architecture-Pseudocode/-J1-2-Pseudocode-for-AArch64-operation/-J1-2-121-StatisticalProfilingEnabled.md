##### ​J1.2.121
StatisticalProfilingEnabled

##### J1.2.121 StatisticalProfilingEnabled

<div>

    // StatisticalProfilingEnabled()
    // =============================
    // Return TRUE if Statistical Profiling is Enabled in the current EL, FALSE otherwise.
    func StatisticalProfilingEnabled() => boolean
    begin
        return StatisticalProfilingEnabled(PSTATE.EL);
    end;
    // StatisticalProfilingEnabled()
    // =============================
    // Return TRUE if Statistical Profiling is Enabled in the specified EL, FALSE otherwise.
    func StatisticalProfilingEnabled(el : bits(2)) => boolean
    begin
        if (!IsFeatureImplemented(FEAT_SPE) || UsingAArch32() ||
              !ProfilingBufferEnabled() || SPEProfilingStopped() || Halted()) then
            return FALSE;
        end;
        let tge_set : boolean = EL2Enabled() && HCR_EL2().TGE == ‘1’;
        let (owning_ss, owning_el) : (SecurityState, bits(2)) = ProfilingBufferOwner();
        if (UInt(owning_el) <  UInt(el) || (tge_set && owning_el == EL1) ||
              owning_ss != SecurityStateAtEL(el))  then
            return FALSE;
        end;
        var spe_bit : bit;
        case el of
            when EL3 => unreachable;
            when EL2 => spe_bit = PMSCR_EL2().E2SPE;
            when EL1 => spe_bit = PMSCR_EL1().E1SPE;
            when EL0 => spe_bit = (if tge_set then PMSCR_EL2().E0HSPE else PMSCR_EL1().E0SPE);
        end;
        return spe_bit == ‘1’;
    end;

</div>
