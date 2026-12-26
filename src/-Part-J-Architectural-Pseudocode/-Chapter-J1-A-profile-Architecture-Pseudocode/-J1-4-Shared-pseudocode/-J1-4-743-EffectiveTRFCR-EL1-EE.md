##### ​J1.4.743 EffectiveTRFCR_EL1_EE

##### J1.4.743 EffectiveTRFCR_EL1_EE

<div>

    // EffectiveTRFCR_EL1_EE()
    // =======================
    // Return the Effective value of TRFCR_EL1.EE for the purpose of controlling the
    // TRBE Profiling exception.
    func EffectiveTRFCR_EL1_EE() => bits(2)
    begin
        if EffectiveTRFCR_EL2_EE() == ‘00’ then
            return ‘00’;
        end;
        var ee : bits(2) = TRFCR_EL1().EE;
        if ee IN {‘01’, ‘10’} then            // Reserved value
            if IsFeatureImplemented(FEAT_NV) then
                ee[0] = ee[1];
            else
                var c : Constraint;
                (c, ee) = ConstrainUnpredictableBits{2}(Unpredictable_RESTRFEE);
                assert c IN {Constraint_DISABLED, Constraint_UNKNOWN};
                if c == Constraint_DISABLED then
                    ee = ‘00’;
                end;
                // Otherwise the value returned by ConstrainUnpredictableBits must be
                // a non-reserved value
            end;
        end;
        return ee;
    end;

</div>
