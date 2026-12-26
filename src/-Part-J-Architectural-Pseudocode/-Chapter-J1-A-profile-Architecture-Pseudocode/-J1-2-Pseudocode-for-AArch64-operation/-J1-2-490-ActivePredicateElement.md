##### ​J1.2.490 ActivePredicateElement

##### J1.2.490 ActivePredicateElement

<div>

    // ActivePredicateElement()
    // ========================
    // Returns TRUE if the predicate bit is 1 and FALSE otherwise
    func ActivePredicateElement{N}(pred : bits(N), e : integer, esize : integer) => boolean
    begin
        assert esize IN {8, 16, 32, 64, 128};
        let n : integer = e * (esize DIV 8);
        assert n >= 0 && n < N;
        return pred[n] == ‘1’;
    end;

</div>
