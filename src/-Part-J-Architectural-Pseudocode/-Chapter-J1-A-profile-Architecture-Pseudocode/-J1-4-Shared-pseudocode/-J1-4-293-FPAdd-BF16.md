##### ​J1.4.293 FPAdd_BF16

##### J1.4.293 FPAdd_BF16

<div>

    // FPAdd_BF16()
    // ============
    // Single-precision add following BFloat16 computation behaviors.
    func FPAdd_BF16(op1 : bits(32), op2 : bits(32), fpcr : FPCR_Type) => bits(32)
    begin
        var result : bits(32);
        let (type1, sign1, value1) : (FPType, bit, real) = BFUnpack{32}(op1);
        let (type2, sign2, value2) : (FPType, bit, real) = BFUnpack{32}(op2);
        if type1 == FPType_QNaN || type2 == FPType_QNaN then
            result = FPDefaultNaN{32}(fpcr);
        else
            let inf1 : boolean  = (type1 == FPType_Infinity);
            let inf2 : boolean  = (type2 == FPType_Infinity);
            let zero1 : boolean = (type1 == FPType_Zero);
            let zero2 : boolean = (type2 == FPType_Zero);
            if inf1 && inf2 && sign1 == NOT(sign2) then
                result = FPDefaultNaN{32}(fpcr);
            elsif (inf1 && sign1 == ‘0’) || (inf2 && sign2 == ‘0’) then
                result = FPInfinity{32}(‘0’);
            elsif (inf1 && sign1 == ‘1’) || (inf2 && sign2 == ‘1’) then
                result = FPInfinity{32}(‘1’);
            elsif zero1 && zero2 && sign1 == sign2 then
                result = FPZero{32}(sign1);
            else
                let result_value : real = value1 + value2;
                if result_value == 0.0 then
                    result = FPZero{32}(‘0’);    // Positive sign when Round to Odd
                else
                    result = BFRound(result_value);
                end;
            end;
        end;
        return result;
    end;

</div>
