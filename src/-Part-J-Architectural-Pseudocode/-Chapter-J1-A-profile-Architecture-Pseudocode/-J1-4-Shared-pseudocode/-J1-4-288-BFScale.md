##### ​J1.4.288 BFScale

##### J1.4.288 BFScale

<div>

    // BFScale()
    // =========
    // Scales BFloat16 operand by 2.0 to the power of the signed integer value.
    func BFScale(op : bits(16), scale : integer, fpcr : FPCR_Type) => bits(16)
    begin
        var result : bits(32);
        let op_s : bits(32) = op :: Zeros{16};
        let (fptype, sign, value) : (FPType, bit, real) = FPUnpack{32}(op_s, fpcr);
        if fptype == FPType_SNaN || fptype == FPType_QNaN then
            result = FPProcessNaN{32}(fptype, op_s, fpcr);
        elsif fptype == FPType_Zero then
            result = FPZero{32}(sign);
        elsif fptype == FPType_Infinity then
            result = FPInfinity{32}(sign);
        else
            FPProcessDenorm(fptype, 32, fpcr);
            let rounding : FPRounding = FPRoundingMode(fpcr);
            let fpexc : boolean = TRUE;
            let clamped_scale : integer = BFClampScale(op, scale);
            result = FPRoundBF{32}(value * (2.0^clamped_scale), fpcr, rounding, fpexc);
        end;
        return result[31:16];
    end;

</div>
