##### ​J1.2.35 EffectivePMEE

##### J1.2.35 EffectivePMEE

<div>

    // EffectivePMEE()
    // ===============
    // Return the Effective value of PMEE from MDCR_ELx or PMECR_EL1, handling reserved encodings:
    // ‘10’ (MDCR_ELx), ‘10’ and ‘01’ (PMECR_EL1).
    func EffectivePMEE(el : bits(2), for_interrupt : boolean) => bits(2)
    begin
        var val : bits(2);
        case el of
            when EL1  => val = PMECR_EL1().PMEE;
            when EL2  => val = MDCR_EL2().PMEE;
            when EL3  => val = MDCR_EL3().PMEE;
            otherwise => unreachable;
        end;
        if (val == ‘10’ || (el == EL1 && val == ‘01’)) then
            var c : Constraint;
            (c, val) = ConstrainUnpredictableBits{2}(Unpredictable_RESPMEE);
            assert c IN {Constraint_DISABLED, Constraint_UNKNOWN};
            if c == Constraint_DISABLED then
                val = if for_interrupt then ‘11’ else ‘00’;
                // Otherwise the value returned by ConstrainUnpredictableBits must be
                // a non-reserved value
            end;
        end;
        return val;
    end;

</div>
