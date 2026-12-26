##### ​J1.2.513 FPCompareUN

##### J1.2.513 FPCompareUN

<div>

    // FPCompareUN()
    // =============
    func FPCompareUN{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => boolean
    begin
        assert N IN {16, 32, 64};
        let (type1, sign1, value1) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr);
        let (type2, sign2, value2) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr);
        if type1 == FPType_SNaN || type2 == FPType_SNaN then
            FPProcessException(FPExc_InvalidOp, fpcr);
        end;
        let result : boolean = (type1 IN {FPType_SNaN, FPType_QNaN} ||
                                    type2 IN {FPType_SNaN, FPType_QNaN});
        if !result then
            FPProcessDenorms(type1, type2, N, fpcr);
        end;
        return result;
    end;

</div>
