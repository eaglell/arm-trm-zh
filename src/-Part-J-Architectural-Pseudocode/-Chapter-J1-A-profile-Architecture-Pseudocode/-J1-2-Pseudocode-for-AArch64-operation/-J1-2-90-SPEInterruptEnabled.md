##### ​J1.2.90 SPEInterruptEnabled

##### J1.2.90 SPEInterruptEnabled

<div>

    // SPEInterruptEnabled()
    // =====================
    // Return TRUE if the SPE interrupt request (PMBIRQ) is enabled, FALSE otherwise.
    func SPEInterruptEnabled() => boolean
    begin
        return EffectivePMSCR_EL1_EE() == ‘00’;
    end;

</div>
