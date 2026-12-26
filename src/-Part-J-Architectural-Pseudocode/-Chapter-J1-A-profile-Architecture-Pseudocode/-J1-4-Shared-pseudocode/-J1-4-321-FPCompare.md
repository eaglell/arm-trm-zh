##### ​J1.4.321 FPCompare

##### J1.4.321 FPCompare

<div>

    // FPCompare()
    // ===========
    func FPCompare{N}(op1 : bits(N), op2 : bits(N), signal_nans : boolean, fpcr : FPCR_Type) => bits(4)
    begin
        assert N IN {16, 32, 64};
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr);
        var result : bits(4);
        if type1 IN {FPType_SNaN, FPType_QNaN} || type2 IN {FPType_SNaN, FPType_QNaN} then
            result = ‘0011’;
            if type1 == FPType_SNaN || type2 == FPType_SNaN || signal_nans then
                FPProcessException(FPExc_InvalidOp, fpcr);
            end;
        else
            FPProcessDenorms(type1, type2, N, fpcr);
            // All non-NaN cases can be evaluated on the values produced by FPUnpack()
            if value1 == value2 then
                result = ‘0110’;
            elsif value1 < value2 then
                result = ‘1000’;
            else  // value1 > value2
                result = ‘0010’;
            end;
        end;
        return result;
    end;

</div>
