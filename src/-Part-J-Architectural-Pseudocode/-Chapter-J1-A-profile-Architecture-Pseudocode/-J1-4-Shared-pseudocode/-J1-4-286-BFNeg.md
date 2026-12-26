##### ​J1.4.286 BFNeg

##### J1.4.286 BFNeg

<div>

    // BFNeg()
    // =======
    func BFNeg(op : bits(16)) => bits(16)
    begin
        let honor_altfp : boolean = TRUE;    // Honor alternate handling
        return BFNeg(op, honor_altfp);
    end;
    // BFNeg()
    // =======
    func BFNeg(op : bits(16), honor_altfp : boolean) => bits(16)
    begin
        if honor_altfp && !UsingAArch32() && IsFeatureImplemented(FEAT_AFP) then
            if FPCR().AH == ‘1’ then
                let fpexc : boolean = FALSE;
                let isbfloat16 : boolean = TRUE;
                let (fptype, -, -) = FPUnpackBase{16}(op, FPCR(), fpexc, isbfloat16);
                if fptype IN {FPType_SNaN, FPType_QNaN} then
                    return op;        // When FPCR().AH=1, sign of NaN has no consequence
                end;
            end;
        end;
        return NOT(op[15]) :: op[14:0];
    end;

</div>
