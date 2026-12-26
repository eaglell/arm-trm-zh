##### ​J1.2.449 FPReduce

##### J1.2.449 FPReduce

<div>

    // FPReduce()
    // ==========
    // Perform the floating-point operation ‘op’ on pairs of elements from the input vector,
    // reducing the vector to a scalar result.
    func FPReduce{esize, N}(op : ReduceOp, input : bits(N),
                            fpcr : FPCR_Type) => bits(esize) recurselimit 8
    begin
        var hi : bits(esize);
        var lo : bits(esize);
        var result : bits(esize);
        let half : integer{} = N DIV 2;
        if N == esize then
            return input[esize-1:0];
        end;
        hi = FPReduce{esize, (N - N DIV 2)}(op, input[N-1:half], fpcr);
        lo = FPReduce{esize, N DIV 2}(op, input[half-1:0], fpcr);
        case op of
            when ReduceOp_FMINNUM =>
                result = FPMinNum{esize}(lo, hi, fpcr);
            when ReduceOp_FMAXNUM =>
                result = FPMaxNum{esize}(lo, hi, fpcr);
            when ReduceOp_FMIN =>
                result = FPMin{esize}(lo, hi, fpcr);
            when ReduceOp_FMAX =>
                result = FPMax{esize}(lo, hi, fpcr);
            when ReduceOp_FADD =>
                result = FPAdd{esize}(lo, hi, fpcr);
        end;
        return result;
    end;

</div>
