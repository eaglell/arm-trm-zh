##### ​J1.2.512 FPCompareNE

##### J1.2.512 FPCompareNE

<div>

    // FPCompareNE()
    // =============
    func FPCompareNE{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => boolean
    begin
        assert N IN {16, 32, 64};
        var result : boolean;
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr);
        let op1_nan : boolean = type1 IN {FPType_SNaN, FPType_QNaN};
        let op2_nan : boolean = type2 IN {FPType_SNaN, FPType_QNaN};
        if op1_nan || op2_nan then
            result = TRUE;
            if type1 == FPType_SNaN || type2 == FPType_SNaN then
                FPProcessException(FPExc_InvalidOp, fpcr);
            end;
        else // All non-NaN cases can be evaluated on the values produced by FPUnpack()
            FPProcessDenorms(type1, type2, N, fpcr);
            result = (value1 != value2);
        end;
        return result;
    end;

</div>
