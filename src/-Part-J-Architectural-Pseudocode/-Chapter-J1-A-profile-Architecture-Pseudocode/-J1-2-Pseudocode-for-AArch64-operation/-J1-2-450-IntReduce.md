##### ​J1.2.450 IntReduce

##### J1.2.450 IntReduce

<div>

    // IntReduce()
    // ===========
    // Perform the integer operation ‘op’ on pairs of elements from the input vector,
    // reducing the vector to a scalar result.
    func IntReduce{esize, N}(op : ReduceOp, input : bits(N)) => bits(esize) recurselimit 8
    begin
        var hi : bits(esize);
        var lo : bits(esize);
        var result : bits(esize);
        let half : integer{} = N DIV 2;
        if N == esize then
            return input[esize-1:0];
        end;
        hi = IntReduce{esize, (N - N DIV 2)}(op, input[N-1:half]);
        lo = IntReduce{esize, N DIV 2}(op, input[half-1:0]);
        case op of
            when ReduceOp_ADD =>
                result = lo + hi;
        end;
        return result;
    end;

</div>
