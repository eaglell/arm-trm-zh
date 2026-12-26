##### ​J1.4.715 GetElem

##### J1.4.715 GetElem

<div>

    // GetElem()
    // =========
    // Extract and return the n-th esize element from vector.
    func GetElem{esize, N}(vector : bits(N),
                          n : integer) => bits(esize)
    begin
        assert n IN {0..(N DIV esize)-1};
        return vector[(n * esize) +: esize];
    end;

</div>
