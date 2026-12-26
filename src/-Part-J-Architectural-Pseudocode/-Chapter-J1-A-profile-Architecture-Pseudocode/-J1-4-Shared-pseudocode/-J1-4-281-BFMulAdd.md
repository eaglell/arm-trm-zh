##### ​J1.4.281 BFMulAdd

##### J1.4.281 BFMulAdd

<div>

    // BFMulAdd()
    // ==========
    // Non-widening BFloat16 fused multiply-add used by SVE2 instructions.
    func BFMulAdd(addend : bits(16), op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type) => bits(16)
    begin
        let fpexc : boolean = TRUE;
        return BFMulAdd(addend, op1, op2, fpcr, fpexc);
    end;
    // BFMulAdd()
    // ==========
    // Non-widening BFloat16 fused multiply-add following computational behaviors
    // corresponding to instructions that read and write BFloat16 values.
    // Calculates addend + op1*op2 with a single rounding.
    // The ‘fpcr’ argument supplies the FPCR control bits.
    func BFMulAdd(addend : bits(16), op1 : bits(16), op2 : bits(16),
                  fpcr : FPCR_Type, fpexc : boolean) => bits(16)
    begin
        let rounding : FPRounding = FPRoundingMode(fpcr);
        var done : boolean;
        var result : bits(32);
        let addend_s : bits(32)  = addend :: Zeros{16};
        let op1_s : bits(32)     = op1 :: Zeros{16};
        let op2_s : bits(32)     = op2 :: Zeros{16};
        let (typeA, signA, valueA) : (FPType, bit, real) = FPUnpack{32}(addend_s, fpcr, fpexc);
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{32}(op1_s, fpcr, fpexc);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{32}(op2_s, fpcr, fpexc);
        let inf1 : boolean  = (type1 == FPType_Infinity);
        let inf2 : boolean  = (type2 == FPType_Infinity);
        let zero1 : boolean = (type1 == FPType_Zero);
        let zero2 : boolean = (type2 == FPType_Zero);
        (done, result) = FPProcessNaNs3{32}(typeA, type1, type2, addend_s, op1_s, op2_s, fpcr, fpexc);
        if !(IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() && fpcr.AH == ‘1’) then
            if typeA == FPType_QNaN && ((inf1 && zero2) || (zero1 && inf2)) then
                result = FPDefaultNaN{32}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            end;
        end;
        if !done then
            let infA : boolean  = (typeA == FPType_Infinity);
            let zeroA : boolean = (typeA == FPType_Zero);
            // Determine sign and type product will have if it does not cause an
            // Invalid Operation.
            let signP : bit = sign1 XOR sign2;
            let infP : boolean  = inf1 || inf2;
            let zeroP : boolean = zero1 || zero2;
            // Non SNaN-generated Invalid Operation cases are multiplies of zero
            // by infinity and additions of opposite-signed infinities.
            let invalidop : boolean = ((inf1 && zero2)
                                       || (zero1 && inf2)
                                       || (infA && infP && signA != signP));
            if invalidop then
                result = FPDefaultNaN{32}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            else
                if fpexc then FPProcessDenorms3(typeA, type1, type2, 32, fpcr); end;
                // Other cases involving infinities produce an infinity of the same sign.
                if (infA && signA == ‘0’) || (infP && signP == ‘0’) then
                    result = FPInfinity{32}(‘0’);
                elsif (infA && signA == ‘1’) || (infP && signP == ‘1’) then
                    result = FPInfinity{32}(‘1’);
                // Cases where the result is exactly zero and its sign is not determined by the
                // rounding mode are additions of same-signed zeros.
                elsif zeroA && zeroP && signA == signP then
                    result = FPZero{32}(signA);
                // Otherwise calculate numerical result and round it.
                else
                    let result_value : real = valueA + (value1 * value2);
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
