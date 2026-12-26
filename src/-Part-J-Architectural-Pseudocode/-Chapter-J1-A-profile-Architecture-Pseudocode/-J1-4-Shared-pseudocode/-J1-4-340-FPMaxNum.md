##### ​J1.4.340 FPMaxNum

##### J1.4.340 FPMaxNum

<div>

    // FPMaxNum()
    // ==========
    func FPMaxNum{N}(op1 : bits(N), op2 : bits(N), fpcr : FPCR_Type) => bits(N)
    begin
        let fpexc : boolean = TRUE;
        return FPMaxNum{N}(op1, op2, fpcr, fpexc);
    end;
    // FPMaxNum()
    // ==========
    func FPMaxNum{N}(op1_in : bits(N), op2_in : bits(N), fpcr : FPCR_Type, fpexc : boolean) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var op1 : bits(N) = op1_in;
        var op2 : bits(N) = op2_in;
        let (type1, -, -) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr, fpexc);
        let (type2, -, -) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr, fpexc);
        let type1_nan : boolean = type1 IN {FPType_QNaN, FPType_SNaN};
        let type2_nan : boolean = type2 IN {FPType_QNaN, FPType_SNaN};
        let altfp : boolean = IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() && fpcr.AH == ‘1’;
        if !(altfp && type1_nan && type2_nan) then
            // Treat a single quiet-NaN as -Infinity.
            if type1 == FPType_QNaN && type2 != FPType_QNaN then
                op1 = FPInfinity{N}(‘1’);
            elsif type1 != FPType_QNaN && type2 == FPType_QNaN then
                op2 = FPInfinity{N}(‘1’);
            end;
        end;
        let altfmaxfmin : boolean = FALSE;    // Restrict use of FMAX/FMIN NaN propagation rules
        let result : bits(N) = FPMax{N}(op1, op2, fpcr, altfmaxfmin, fpexc);
        return result;
    end;

</div>
