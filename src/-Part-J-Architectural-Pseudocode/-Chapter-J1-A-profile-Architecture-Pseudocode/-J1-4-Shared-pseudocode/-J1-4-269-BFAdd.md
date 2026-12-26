##### ​J1.4.269 BFAdd

##### J1.4.269 BFAdd

<div>

    // BFAdd()
    // =======
    // Non-widening BFloat16 addition used by SVE2 instructions.
    func BFAdd{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        let fpexc : boolean = TRUE;
        return BFAdd{N}(op1, op2, fpcr, fpexc);
    end;
    // BFAdd()
    // =======
    // Non-widening BFloat16 addition following computational behaviors
    // corresponding to instructions that read and write BFloat16 values.
    // Calculates op1 + op2.
    // The ‘fpcr’ argument supplies the FPCR control bits.
    func BFAdd{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type, fpexc : boolean) => bits(N)
    begin
        assert N == 16;
        let rounding : FPRounding = FPRoundingMode(fpcr);
        var done : boolean;
        var result : bits(2*N);
        let op1_s : bits(2*N) = op1 :: Zeros{N};
        let op2_s : bits(2*N) = op2 :: Zeros{N};
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{2*N}(op1_s, fpcr, fpexc);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{2*N}(op2_s, fpcr, fpexc);
        (done, result) = FPProcessNaNs{2*N}(type1, type2, op1_s, op2_s, fpcr, fpexc);
        if !done then
            let inf1 : boolean  = (type1 == FPType_Infinity);
            let inf2 : boolean  = (type2 == FPType_Infinity);
            let zero1 : boolean = (type1 == FPType_Zero);
            let zero2 : boolean = (type2 == FPType_Zero);
            if inf1 && inf2 && sign1 == NOT(sign2) then
                result = FPDefaultNaN{2*N}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            else
                if fpexc then FPProcessDenorms(type1, type2, 2*N, fpcr); end;
                if (inf1 && sign1 == ‘0’) || (inf2 && sign2 == ‘0’) then
                    result = FPInfinity{2*N}(‘0’);
                elsif (inf1 && sign1 == ‘1’) || (inf2 && sign2 == ‘1’) then
                    result = FPInfinity{2*N}(‘1’);
                elsif zero1 && zero2 && sign1 == sign2 then
                    result = FPZero{2*N}(sign1);
                else
                    let result_value : real = value1 + value2;
                    if result_value == 0.0 then  // Sign of exact zero result depends on rounding mode
                        let result_sign : bit = if rounding == FPRounding_NEGINF then ‘1’ else ‘0’;
                        result = FPZero{2*N}(result_sign);
                    else
                        result = FPRoundBF{2*N}(result_value, fpcr, rounding, fpexc);
                    end;
                end;
            end;
        end;
        return result[2*N-1:N];
    end;

</div>
