##### ​J1.4.767 EffectiveE0TRE

##### J1.4.767 EffectiveE0TRE

<div>

    // EffectiveE0TRE()
    // ================
    // Returns effective E0TRE value
    func EffectiveE0TRE() => bit
    begin
        return if ELUsingAArch32(EL1) then TRFCR().E0TRE else TRFCR_EL1().E0TRE;
    end;

</div>
