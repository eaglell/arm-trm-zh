##### ​J1.4.769 EffectiveE2TRE

##### J1.4.769 EffectiveE2TRE

<div>

    // EffectiveE2TRE()
    // ================
    // Returns effective E2TRE value
    func EffectiveE2TRE() => bit
    begin
        return if UsingAArch32() then HTRFCR().E2TRE else TRFCR_EL2().E2TRE;
    end;

</div>
