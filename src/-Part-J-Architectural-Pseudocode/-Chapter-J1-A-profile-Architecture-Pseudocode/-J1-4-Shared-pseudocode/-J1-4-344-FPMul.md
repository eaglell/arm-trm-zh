##### ​J1.4.344 FPMul

##### J1.4.344 FPMul

<div>

    // FPMul()
    // =======
    func FPMul{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr);
        var (done, result) : (boolean, bits(N)) = FPProcessNaNs{N}(type1, type2, op1, op2, fpcr);
        if !done then
            let inf1 : boolean  = (type1 == FPType_Infinity);
            let inf2 : boolean  = (type2 == FPType_Infinity);
            let zero1 : boolean = (type1 == FPType_Zero);
            let zero2 : boolean = (type2 == FPType_Zero);
            if (inf1 && zero2) || (zero1 && inf2) then
                result = FPDefaultNaN{N}(fpcr);
                FPProcessException(FPExc_InvalidOp, fpcr);
            else
                FPProcessDenorms(type1, type2, N, fpcr);
                if inf1 || inf2 then
                    result = FPInfinity{N}(sign1 XOR sign2);
                elsif zero1 || zero2 then
                    result = FPZero{N}(sign1 XOR sign2);
                else
                    result = FPRound{N}(value1*value2, fpcr);
                end;
            end;
        end;
        return result;
    end;

</div>
