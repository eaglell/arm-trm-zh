##### ​J1.2.37 PMUExceptionMasked

##### J1.2.37 PMUExceptionMasked

<div>

    // PMUExceptionMasked()
    // ====================
    // Return TRUE if the PMU Exception is masked at the specified target Exception level
    // relative to the specified source Exception level, and by the value of PSTATE.PM,
    // and FALSE otherwise.
    func PMUExceptionMasked(target_el : bits(2), from_el : bits(2), pm : bit) => boolean
    begin
        assert IsFeatureImplemented(FEAT_EBEP);
        let for_interrupt : boolean = FALSE;
        if Halted() then
            return TRUE;
        elsif UInt(target_el) < UInt(from_el) then
            return TRUE;
        elsif (from_el == EL2 && target_el == EL2 &&
                 EffectivePMEE(EL2, for_interrupt) != ‘11’) then
            return TRUE;
        elsif target_el == from_el && (PMECR_EL1().KPME == ‘0’ || pm == ‘1’) then
            return TRUE;
        end;
        return FALSE;
    end;

</div>
