##### ​J1.2.38 PMUInterruptEnabled

##### J1.2.38 PMUInterruptEnabled

<div>

    // PMUInterruptEnabled()
    // =====================
    // Return TRUE if the PMU interrupt request (PMUIRQ) is enabled, FALSE otherwise.
    func PMUInterruptEnabled() => boolean
    begin
        if !IsFeatureImplemented(FEAT_EBEP) then
            return TRUE;
        end;
        var enabled : boolean;
        let for_interrupt : boolean = TRUE;
        let pmee_el3 : bits(2) = EffectivePMEE(EL3, for_interrupt);
        let pmee_el2 : bits(2) = EffectivePMEE(EL2, for_interrupt);
        let pmee_el1 : bits(2) = EffectivePMEE(EL1, for_interrupt);
        if HaveEL(EL3) && pmee_el3 != ‘01’ then
            enabled = pmee_el3 == ‘00’;
        elsif EL2Enabled() && pmee_el2 != ‘01’ then
            enabled = pmee_el2 == ‘00’;
        else
            enabled = pmee_el1 == ‘00’;
        end;
        return enabled;
    end;

</div>
