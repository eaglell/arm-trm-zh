##### ​J1.4.322 FPCompareEQ

##### J1.4.322 FPCompareEQ

<div>

    // FPCompareEQ()
    // =============
    func FPCompareEQ{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => boolean
    begin
        assert N IN {16, 32, 64};
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr);
        var result : boolean;
        if type1 IN {FPType_SNaN, FPType_QNaN} || type2 IN {FPType_SNaN, FPType_QNaN} then
            result = FALSE;
            if type1 == FPType_SNaN || type2 == FPType_SNaN then
                FPProcessException(FPExc_InvalidOp, fpcr);
            end;
        else
            FPProcessDenorms(type1, type2, N, fpcr);
            // All non-NaN cases can be evaluated on the values produced by FPUnpack()
            result = (value1 == value2);
        end;
        return result;
    end;

</div>
