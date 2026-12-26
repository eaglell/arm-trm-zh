##### ​J1.4.451 EffectiveTCMA

##### J1.4.451 EffectiveTCMA

<div>

    // EffectiveTCMA()
    // ===============
    // Returns the effective TCMA of a virtual address in the stage 1 translation regime for “el”.
    readonly func EffectiveTCMA(address : bits(64), el : bits(2)) => bit
    begin
        var tcma : bit;
        assert HaveEL(el);
        let regime : bits(2) = S1TranslationRegime(el);
        assert !ELUsingAArch32(regime);
        case regime of
            when EL1 =>
                tcma = if address[55] == ‘1’ then TCR_EL1().TCMA1 else TCR_EL1().TCMA0;
            when EL2 =>
                if IsFeatureImplemented(FEAT_VHE) && ELIsInHost(el) then
                    tcma = if address[55] == ‘1’ then TCR_EL2().TCMA1 else TCR_EL2().TCMA0;
                else
                    tcma = TCR_EL2().TCMA;
                end;
            when EL3 =>
                tcma = TCR_EL3().TCMA;
        end;
        return tcma;
    end;

</div>
