##### ​J1.4.128 ReservedPMUThreshold

##### J1.4.128 ReservedPMUThreshold

<div>

    // ReservedPMUThreshold()
    // ======================
    // Checks if the given PMEVTYPER_EL0(n).[TC,TE,TLC] values are reserved and will
    // generate Constrained Unpredictable behavior, otherwise return Constraint_NONE.
    func ReservedPMUThreshold(n : integer, tc_in : bits(3),
                              te_in : bit, tlc_in : bits(2)) => (Constraint, bits(3), bit, bits(2))
    begin
        var tc : bits(3) = tc_in;
        var te : bit = te_in;
        var tlc : bits(2) = tlc_in;
        var reserved : boolean = FALSE;
        if IsFeatureImplemented(FEAT_PMUv3_EDGE) then
            if te == ‘1’ && tc[1:0] == ‘00’ then      // Edge condition
                reserved = TRUE;
            end;
        else
            te = ‘0’;                                 // Control is RES0
        end;
        if IsFeatureImplemented(FEAT_PMUv3_TH2) && (n MOD 2) == 1 then
            if tlc == ‘11’ then                       // Reserved value
                reserved = TRUE;
            end;
            if te == ‘1’ then                         // Edge condition
                if tlc == ‘01’ then
                    reserved = TRUE;
                end;
            else                                      // Threshold condition
                if tc[0] == ‘1’ && tlc == ‘10’ then
                    reserved = TRUE;
                end;
            end;
        else
            tlc = ‘00’;                               // Controls are RES0
        end;
        var c : Constraint = Constraint_NONE;
        if reserved then
            var unpred_reserved_bits : bits(6);
            (c, unpred_reserved_bits) = ConstrainUnpredictableBits{6}(Unpredictable_RESTC);
            tc  = unpred_reserved_bits[5:3];
            te  = unpred_reserved_bits[2];
            tlc = unpred_reserved_bits[1:0];
        end;
        return (c, tc, te, tlc);
    end;

</div>
