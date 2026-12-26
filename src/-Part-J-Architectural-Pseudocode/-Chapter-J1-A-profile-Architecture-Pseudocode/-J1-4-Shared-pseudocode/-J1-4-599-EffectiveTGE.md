##### ​J1.4.599 EffectiveTGE

##### J1.4.599 EffectiveTGE

<div>

    // EffectiveTGE()
    // ==============
    // Returns the Effective value of TGE.
    readonly func EffectiveTGE() => bit
    begin
        if EL2Enabled() then
            return if ELUsingAArch32(EL2) then HCR().TGE else HCR_EL2().TGE;
        else
            return ‘0’;        // Effective value of TGE is zero
        end;
    end;

</div>
