##### ​J1.4.374 FPSqrt

##### J1.4.374 FPSqrt

<div>

    // FPSqrt()
    // ========
    func FPSqrt{N}(op : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var (fptype, sign, value) : (FPType, bit, real) = FPUnpack{N}(op, fpcr);
        var result : bits(N);
        if fptype == FPType_SNaN || fptype == FPType_QNaN then
            result = FPProcessNaN{N}(fptype, op, fpcr);
        elsif sign == ‘1’ && fptype != FPType_Zero then
            result = FPDefaultNaN{N}(fpcr);
            FPProcessException(FPExc_InvalidOp, fpcr);
        else
            FPProcessDenorm(fptype, N, fpcr);
            if fptype == FPType_Zero then
                result = FPZero{N}(sign);
            elsif fptype == FPType_Infinity && sign == ‘0’ then
                result = FPInfinity{N}(sign);
            else
                var prec : integer;
                if N == 16 then
                    prec = 13; // 10 fraction bits + 3
                elsif N == 32 then
                    prec = 26; // 23 fraction bits + 3
                else // N == 64
                    prec = 55; // 52 fraction bits + 3
                end;
                value = SqrtRounded(value, prec);
                result = FPRound{N}(value, fpcr);
            end;
        end;
        return result;
    end;

</div>
