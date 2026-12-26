##### ​J1.2.517 FPLogB

##### J1.2.517 FPLogB

<div>

    // FPLogB()
    // ========
    func FPLogB{N}(op : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var result : integer;
        var (fptype, sign, value) : (FPType, bit, real) = FPUnpack{N}(op, fpcr);
        if fptype == FPType_SNaN || fptype == FPType_QNaN || fptype == FPType_Zero then
            FPProcessException(FPExc_InvalidOp, fpcr);
            result = -(2^(N-1));            // MinInt, 100..00
        elsif fptype == FPType_Infinity then
            result = 2^(N-1) - 1;           // MaxInt, 011..11
        else
            FPProcessDenorm(fptype, N, fpcr);
            // FPUnpack has already scaled a subnormal input
            value = Abs(value);
            (value, result) = NormalizeReal(value);
        end;
        return result[N-1:0];
    end;

</div>
