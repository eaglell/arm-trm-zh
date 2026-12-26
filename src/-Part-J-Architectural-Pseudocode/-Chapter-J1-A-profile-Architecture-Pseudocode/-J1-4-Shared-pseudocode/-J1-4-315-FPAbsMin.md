##### ​J1.4.315 FPAbsMin

##### J1.4.315 FPAbsMin

<div>

    // FPAbsMin()
    // ==========
    // Compare absolute value of two operands and return the smaller absolute
    // value without rounding.
    func FPAbsMin{N}(op1_in : bits(N), op2_in : bits(N), fpcr_in : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        var done : boolean;
        var result : bits(N);
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.[AH, FIZ, FZ, FZ16] = ‘0000’;
        let op1 : bits(N) = ‘0’::op1_in[N-2:0];
        let op2 : bits(N) = ‘0’::op2_in[N-2:0];
        let (type1, -, value1) : (FPType, bit, real) = FPUnpack{N}(op1, fpcr);
        let (type2, -, value2) : (FPType, bit, real) = FPUnpack{N}(op2, fpcr);
        (done, result) = FPProcessNaNs{N}(type1, type2, op1_in, op2_in, fpcr);
        if !done then
            // This condition covers all results other than NaNs,
            // including Zero & Infinity
            result = if value1 < value2 then op1 else op2;
        end;
        return result;
    end;

</div>
