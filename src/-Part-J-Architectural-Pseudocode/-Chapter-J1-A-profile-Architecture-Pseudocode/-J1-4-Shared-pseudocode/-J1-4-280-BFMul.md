##### ​J1.4.280 BFMul

##### J1.4.280 BFMul

<div>

    // BFMul()
    // =======
    // Non-widening BFloat16 multiply used by SVE2 instructions.
    func BFMul(op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type) => bits(16)
    begin
        let fpexc : boolean = TRUE;
        return BFMul(op1, op2, fpcr, fpexc);
    end;
    // BFMul()
    // =======
    // Non-widening BFloat16 multiply following computational behaviors
    // corresponding to instructions that read and write BFloat16 values.
    // Calculates op1 * op2.
    // The ‘fpcr’ argument supplies the FPCR control bits.
    func BFMul(op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type, fpexc : boolean) => bits(16)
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
            if (inf1 && zero2) || (zero1 && inf2) then
                result = FPDefaultNaN{32}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            else
                if fpexc then FPProcessDenorms(type1, type2, 32, fpcr); end;
                if inf1 || inf2 then
                    result = FPInfinity{32}(sign1 XOR sign2);
                elsif zero1 || zero2 then
                    result = FPZero{32}(sign1 XOR sign2);
                else
                    result = FPRoundBF{32}(value1*value2, fpcr, rounding, fpexc);
                end;
            end;
        end;
        return result[31:16];
    end;

</div>
