##### ​J1.4.289 BFSub

##### J1.4.289 BFSub

<div>

    // BFSub()
    // =======
    // Non-widening BFloat16 subtraction used by SVE2 instructions.
    func BFSub(op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type) => bits(16)
    begin
        let fpexc : boolean = TRUE;
        return BFSub(op1, op2, fpcr, fpexc);
    end;
    // BFSub()
    // =======
    // Non-widening BFloat16 subtraction following computational behaviors
    // corresponding to instructions that read and write BFloat16 values.
    // Calculates op1 - op2.
    // The ‘fpcr’ argument supplies the FPCR control bits.
    func BFSub(op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type, fpexc : boolean) => bits(16)
    begin
        let rounding : FPRounding = FPRoundingMode(fpcr);
        var done : boolean;
        var result : bits(32);
        let op1_s : bits(32) = op1 :: Zeros{16};
        let op2_s : bits(32) = op2 :: Zeros{16};
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{32}(op1_s, fpcr, fpexc);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{32}(op2_s, fpcr, fpexc);
        (done, result) = FPProcessNaNs{32}(type1, type2, op1_s, op2_s, fpcr, fpexc);
        if !done then
            let inf1 : boolean  = (type1 == FPType_Infinity);
            let inf2 : boolean  = (type2 == FPType_Infinity);
            let zero1 : boolean = (type1 == FPType_Zero);
            let zero2 : boolean = (type2 == FPType_Zero);
            if inf1 && inf2 && sign1 == sign2 then
                result = FPDefaultNaN{32}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            else
                if fpexc then FPProcessDenorms(type1, type2, 32, fpcr); end;
                if (inf1 && sign1 == ‘0’) || (inf2 && sign2 == ‘1’) then
                    result = FPInfinity{32}(‘0’);
                elsif (inf1 && sign1 == ‘1’) || (inf2 && sign2 == ‘0’) then
                    result = FPInfinity{32}(‘1’);
                elsif zero1 && zero2 && sign1 == NOT(sign2) then
                    result = FPZero{32}(sign1);
                else
                    let result_value : real = value1 - value2;
                    if result_value == 0.0 then  // Sign of exact zero result depends on rounding mode
                        let result_sign : bit = if rounding == FPRounding_NEGINF then ‘1’ else ‘0’;
                        result = FPZero{32}(result_sign);
                    else
                        result = FPRoundBF{32}(result_value, fpcr, rounding, fpexc);
                    end;
                end;
            end;
        end;
        return result[31:16];
    end;

</div>
