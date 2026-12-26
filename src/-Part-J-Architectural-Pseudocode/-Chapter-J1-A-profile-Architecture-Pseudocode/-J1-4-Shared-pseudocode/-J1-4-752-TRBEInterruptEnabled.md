##### ​J1.4.752 TRBEInterruptEnabled

##### J1.4.752 TRBEInterruptEnabled

<div>

    // TRBEInterruptEnabled()
    // ======================
    // Return TRUE if the TRBE interrupt request (TRBIRQ) is enabled, FALSE otherwise.
    func TRBEInterruptEnabled() => boolean
    begin
        return EffectiveTRFCR_EL1_EE() == ‘00’;
    end;

</div>
