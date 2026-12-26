##### ​J1.4.165 EffectiveHCR_AMO

##### J1.4.165 EffectiveHCR_AMO

<div>

    // EffectiveHCR_AMO()
    // ==================
    // Return the Effective value of HCR_EL2.AMO.
    readonly func EffectiveHCR_AMO() => bit
    begin
        if EffectiveTGE() == ‘1’ then
            return (if ELUsingAArch32(EL2) || EffectiveHCR_EL2_E2H() == ‘0’ then ‘1’ else ‘0’);
        elsif EL2Enabled() then
            return (if ELUsingAArch32(EL2) then HCR().AMO else HCR_EL2().AMO);
        else
            return ‘0’;
        end;
    end;

</div>
