##### ​J1.2.549 PredicateElement

##### J1.2.549 PredicateElement

<div>

    // PredicateElement()
    // ==================
    // Returns the predicate bit
    func PredicateElement{N}(pred : bits(N), e : integer, esize : integer) => bit
    begin
        assert esize IN {8, 16, 32, 64, 128};
        let n : integer = e * (esize DIV 8);
        assert n >= 0 && n < N;
        return pred[n];
    end;

</div>
