##### ​J1.4.450 EffectiveTBI

##### J1.4.450 EffectiveTBI

<div>

    // EffectiveTBI()
    // ==============
    // Returns the effective TBI in the AArch64 stage 1 translation regime for “el”.
    readonly func EffectiveTBI(address : bits(64), IsInstr : boolean, el : bits(2)) => bit
    begin
        var tbi : bit;
        var tbid : bit;
        assert HaveEL(el);
        let regime : bits(2) = S1TranslationRegime(el);
        assert !ELUsingAArch32(regime);
        case regime of
            when EL1 =>
                tbi = if address[55] == ‘1’ then TCR_EL1().TBI1 else TCR_EL1().TBI0;
                if IsFeatureImplemented(FEAT_PAuth) then
                    tbid = if address[55] == ‘1’ then TCR_EL1().TBID1 else TCR_EL1().TBID0;
                end;
            when EL2 =>
                if IsFeatureImplemented(FEAT_VHE) && ELIsInHost(el) then
                    tbi = if address[55] == ‘1’ then TCR_EL2().TBI1 else TCR_EL2().TBI0;
                    if IsFeatureImplemented(FEAT_PAuth) then
                        tbid = if address[55] == ‘1’ then TCR_EL2().TBID1 else TCR_EL2().TBID0;
                    end;
                else
                    tbi = TCR_EL2().TBI;
                    if IsFeatureImplemented(FEAT_PAuth) then tbid = TCR_EL2().TBID; end;
                end;
            when EL3 =>
                tbi = TCR_EL3().TBI;
                if IsFeatureImplemented(FEAT_PAuth) then tbid = TCR_EL3().TBID; end;
        end;
        return (if (tbi == ‘1’ && (!IsFeatureImplemented(FEAT_PAuth) || tbid == ‘0’ ||
                !IsInstr)) then ‘1’ else ‘0’);
    end;

</div>
