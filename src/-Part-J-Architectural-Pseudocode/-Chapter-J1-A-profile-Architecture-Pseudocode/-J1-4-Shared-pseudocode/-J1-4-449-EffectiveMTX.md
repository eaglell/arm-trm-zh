##### ​J1.4.449 EffectiveMTX

##### J1.4.449 EffectiveMTX

<div>

    // EffectiveMTX()
    // ==============
    // Returns the effective MTX in the AArch64 stage 1 translation regime for “el”.
    readonly func EffectiveMTX(address : bits(64), is_instr : boolean, el : bits(2)) => bit
    begin
        var mtx : bit;
        assert HaveEL(el);
        let regime : bits(2) = S1TranslationRegime(el);
        assert !ELUsingAArch32(regime);
        if is_instr then
            mtx = ‘0’;
        else
            case regime of
                when EL1 =>
                    mtx = if address[55] == ‘1’ then TCR_EL1().MTX1 else TCR_EL1().MTX0;
                when EL2 =>
                    if IsFeatureImplemented(FEAT_VHE) && ELIsInHost(el) then
                        mtx = if address[55] == ‘1’ then TCR_EL2().MTX1 else TCR_EL2().MTX0;
                    else
                        mtx = TCR_EL2().MTX;
                    end;
                when EL3 =>
                    mtx = TCR_EL3().MTX;
            end;
        end;
        return mtx;
    end;

</div>
