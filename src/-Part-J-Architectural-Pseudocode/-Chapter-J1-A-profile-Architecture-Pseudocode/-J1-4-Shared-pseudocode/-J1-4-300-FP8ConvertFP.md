##### ​J1.4.300 FP8ConvertFP

##### J1.4.300 FP8ConvertFP

<div>

    // FP8ConvertFP()
    // ==============
    // Converts an FP8 operand to half-precision value.
    func FP8ConvertFP(op : bits(8), issrc2 : boolean, fpcr : FPCR_Type, fpmr : FPMR_Type) => bits(16)
    begin
        let isbfloat16 : boolean = FALSE;
        return FP8ConvertFP{16}(op, issrc2, fpcr, fpmr, isbfloat16);
    end;
    // FP8ConvertFP()
    // ==============
    // Converts an FP8 operand to half-precision or BFloat16 value.
    // The downscaling factor in FPMR.LSCALE or FPMR.LSCALE2 is applied to
    // the value before rounding.
    func FP8ConvertFP{M}(op : bits(8), issrc2 : boolean, fpcr_in : FPCR_Type, fpmr : FPMR_Type,
                         isbfloat16 : boolean) => bits(M)
    begin
        assert M IN {16, 32};
        var result : bits(M);
        let fpexc : boolean = TRUE;
        var fpcr : FPCR_Type = fpcr_in;
        // Do not flush denormal inputs and outputs to zero.
        // Do not support alternative half-precision format.
        fpcr.[FIZ, FZ, FZ16, AHP] = ‘0000’;
        let rounding : FPRounding = FPRounding_TIEEVEN;
        let fp8type : FP8Type = (if issrc2 then FP8DecodeType(fpmr.F8S2)
                                    else FP8DecodeType(fpmr.F8S1));
        let (fptype, sign, value) : (FPType, bit, real) = FP8Unpack{8}(op, fp8type);
        if fptype == FPType_SNaN || fptype == FPType_QNaN then
            result = FPDefaultNaN{M}(fpcr);
            if fptype == FPType_SNaN then
                FPProcessException(FPExc_InvalidOp, fpcr);
            end;
        elsif fptype == FPType_Infinity then
            result = FPInfinity{M}(sign);
        elsif fptype == FPType_Zero then
            result = FPZero{M}(sign);
        else
            var dscale : integer;
            if issrc2 then
                dscale = (if M == 16 then UInt(fpmr.LSCALE2[3:0])
                          else UInt(fpmr.LSCALE2[5:0]));
            else
                dscale = (if M == 16 then UInt(fpmr.LSCALE[3:0])
                           else UInt(fpmr.LSCALE[5:0]));
            end;
            let result_value : real = value * (2.0^-dscale);
            result = FPRoundBase{M}(result_value, fpcr, rounding, isbfloat16, fpexc);
        end;
        return result;
    end;

</div>
