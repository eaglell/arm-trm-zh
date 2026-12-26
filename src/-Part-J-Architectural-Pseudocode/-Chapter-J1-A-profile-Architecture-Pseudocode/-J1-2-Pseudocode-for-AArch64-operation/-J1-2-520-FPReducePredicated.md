##### ​J1.2.520 FPReducePredicated

##### J1.2.520 FPReducePredicated

<div>

    // FPReducePredicated()
    // ====================
    func FPReducePredicated{esize, N, M}(op : ReduceOp, input : bits(N), mask : bits(M),
                                         identity : bits(esize), fpcr : FPCR_Type) => bits(esize)
    begin
        assert N == (M * 8);
        assert IsPow2(N);
        var operand : bits(N);
        let elements : integer = N DIV esize;
        for e = 0 to elements-1 do
            if e * esize < N && ActivePredicateElement{M}(mask, e, esize) then
                operand[(e * esize) +: esize] = input[(e * esize) +: esize];
            else
                operand[(e * esize) +: esize] = identity;
            end;
        end;
        return FPReduce{esize, N}(op, operand, fpcr);
    end;

</div>
