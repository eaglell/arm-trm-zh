##### ​J1.4.544 EffectiveIESB

##### J1.4.544 EffectiveIESB

<div>

    // EffectiveIESB()
    // ===============
    // Returns the Effective value of SCTLR_ELx().IESB.
    func EffectiveIESB(target_el : bits(2)) => bit
    begin
        if EffectiveNMEA(target_el) == ‘1’ then return ‘1’; end;
        return SCTLR_EL(target_el).IESB;
    end;

</div>
