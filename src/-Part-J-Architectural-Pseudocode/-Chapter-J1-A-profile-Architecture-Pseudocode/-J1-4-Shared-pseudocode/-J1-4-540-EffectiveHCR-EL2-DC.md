##### ​J1.4.540 EffectiveHCR_EL2_DC

##### J1.4.540 EffectiveHCR_EL2_DC

<div>

    // EffectiveHCR_EL2_DC()
    // =====================
    // Returns the Effective value of HCR_EL2().DC.
    readonly func EffectiveHCR_EL2_DC() => bit
    begin
        return HCR_EL2().DC;
    end;

</div>
