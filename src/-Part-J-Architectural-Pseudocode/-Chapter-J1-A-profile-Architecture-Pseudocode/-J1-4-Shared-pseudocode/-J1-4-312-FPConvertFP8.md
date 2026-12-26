##### ​J1.4.312 FPConvertFP8

##### J1.4.312 FPConvertFP8

<div>

    // FPConvertFP8()
    // ==============
    // Converts a half-precision or single-precision OP to FP8 value.
    // The scaling factor in FPMR.NSCALE is applied to the value before rounding.
    func FPConvertFP8{M, N}(op : bits(N), fpcr_in : FPCR_Type, fpmr : FPMR_Type) => bits(M)
    begin
        assert N IN {16, 32} && M == 8;
        var result : bits(M);
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.[FIZ, FZ, FZ16] = ‘000’;    // Do not flush denormal inputs and outputs to zero
        let fp8type : FP8Type = FP8DecodeType(fpmr.F8D);
        let fpexc : boolean = FALSE; // Do not generate Input Denormal exceptions while unpacking.
        let (fptype, sign, value) : (FPType, bit, real) = FPUnpack{N}(op, fpcr, fpexc);
        if fp8type == FP8Type_UNSUPPORTED then
            result = Ones{M};
            FPProcessException(FPExc_InvalidOp, fpcr);
        elsif fptype == FPType_SNaN || fptype == FPType_QNaN then
            result = FP8DefaultNaN{M}(fp8type, fpcr);     // Always generate default NaN as result
            if fptype == FPType_SNaN then
                FPProcessException(FPExc_InvalidOp, fpcr);
            end;
        elsif fptype == FPType_Infinity then
            result = (if fpmr.OSC == ‘0’ then FP8Infinity{M}(fp8type, sign)
                      else FP8MaxNormal{M}(fp8type, sign));
        elsif fptype == FPType_Zero then
            result = FP8Zero{M}(fp8type, sign);
        else
            let scale : integer = if N == 16 then SInt(fpmr.NSCALE[4:0]) else SInt(fpmr.NSCALE);
            let result_value : real = value * (2.0^scale);
            result = FP8Round{M}(result_value, fp8type, fpcr, fpmr);
        end;
        return result;
    end;

</div>
