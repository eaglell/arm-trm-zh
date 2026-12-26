##### ​J1.4.285 BFMulH

##### J1.4.285 BFMulH

<div>

    // BFMulH()
    // ========
    // BFloat16 widening multiply to single-precision following BFloat16
    // computation behaviors.
    func BFMulH(op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type) => bits(32)
    begin
        var result : bits(32);
        let (type1, sign1, value1) : (FPType, bit, real) = BFUnpack{16}(op1);
        let (type2, sign2, value2) : (FPType, bit, real) = BFUnpack{16}(op2);
        if type1 == FPType_QNaN || type2 == FPType_QNaN then
            result = FPDefaultNaN{32}(fpcr);
        else
            let inf1 : boolean  = (type1 == FPType_Infinity);
            let inf2 : boolean  = (type2 == FPType_Infinity);
            let zero1 : boolean = (type1 == FPType_Zero);
            let zero2 : boolean = (type2 == FPType_Zero);
            if (inf1 && zero2) || (zero1 && inf2) then
                result = FPDefaultNaN{32}(fpcr);
            elsif inf1 || inf2 then
                result = FPInfinity{32}(sign1 XOR sign2);
            elsif zero1 || zero2 then
                result = FPZero{32}(sign1 XOR sign2);
            else
                result = BFRound(value1*value2);
            end;
        end;
        return result;
    end;

</div>
