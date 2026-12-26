##### ​J1.4.768 EffectiveE1TRE

##### J1.4.768 EffectiveE1TRE

<div>

    // EffectiveE1TRE()
    // ================
    // Returns effective E1TRE value
    func EffectiveE1TRE() => bit
    begin
        return if UsingAArch32() then TRFCR().E1TRE else TRFCR_EL1().E1TRE;
    end;

</div>
