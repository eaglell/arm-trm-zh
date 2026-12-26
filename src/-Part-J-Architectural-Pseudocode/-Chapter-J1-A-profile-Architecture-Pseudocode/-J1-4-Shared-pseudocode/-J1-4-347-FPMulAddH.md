##### ​J1.4.347 FPMulAddH

##### J1.4.347 FPMulAddH

<div>

    // FPMulAddH()
    // ===========
    // Calculates addend + op1*op2.
    func FPMulAddH(addend : bits(32), op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type) => bits(32)
    begin
        let fpexc : boolean = TRUE;       // Generate floating-point exceptions
        return FPMulAddH(addend, op1, op2, fpcr, fpexc);
    end;
    // FPMulAddH()
    // ===========
    // Calculates addend + op1*op2.
    func FPMulAddH(addend : bits(32), op1 : bits(16), op2 : bits(16),
                   fpcr : FPCR_Type, fpexc : boolean) => bits(32)
    begin
        let rounding : FPRounding = FPRoundingMode(fpcr);
        let (typeA, signA, valueA) : (FPType, bit, real)  = FPUnpack{32}(addend, fpcr, fpexc);
        let (type1, sign1, value1) : (FPType, bit, real)  = FPUnpack{16}(op1, fpcr, fpexc);
        let (type2, sign2, value2) : (FPType, bit, real)  = FPUnpack{16}(op2, fpcr, fpexc);
        let inf1 : boolean = (type1 == FPType_Infinity);
        let zero1 : boolean = (type1 == FPType_Zero);
        let inf2 : boolean = (type2 == FPType_Infinity);
        let zero2 : boolean = (type2 == FPType_Zero);
        var (done, result) = FPProcessNaNs3H(typeA, type1, type2, addend, op1, op2, fpcr, fpexc);
        if !(IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() && fpcr.AH == ‘1’) then
            if typeA == FPType_QNaN && ((inf1 && zero2) || (zero1 && inf2)) then
                result = FPDefaultNaN{32}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            end;
        end;
        if !done then
            let infA : boolean = (typeA == FPType_Infinity);
            let zeroA : boolean = (typeA == FPType_Zero);
            // Determine sign and type product will have if it does not cause an
            // Invalid Operation.
            let signP : bit = sign1 XOR sign2;
            let infP : boolean  = inf1 || inf2;
            let zeroP : boolean = zero1 || zero2;
            // Non SNaN-generated Invalid Operation cases are multiplies of zero by infinity and
            // additions of opposite-signed infinities.
            let invalidop : boolean = ((inf1 && zero2)
                                       || (zero1 && inf2)
                                       || (infA && infP && signA != signP));
            if invalidop then
                result = FPDefaultNaN{32}(fpcr);
                if fpexc then FPProcessException(FPExc_InvalidOp, fpcr); end;
            // Other cases involving infinities produce an infinity of the same sign.
            else
                if fpexc then FPProcessDenorm(typeA, 32, fpcr); end;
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
                    if result_value == 0.0 then // Sign of exact zero result depends on rounding mode
                        let result_sign : bit = if rounding == FPRounding_NEGINF then ‘1’ else ‘0’;
                        result = FPZero{32}(result_sign);
                    else
                        result = FPRound{32}(result_value, fpcr, rounding, fpexc);
                    end;
                end;
            end;
        end;
        return result;
    end;

</div>
