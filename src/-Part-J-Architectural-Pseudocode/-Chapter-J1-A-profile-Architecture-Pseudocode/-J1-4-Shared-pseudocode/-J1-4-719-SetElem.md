##### ​J1.4.719 SetElem

##### J1.4.719 SetElem

<div>

    // SetElem()
    // =========
    // Writes elem into the n-th esize element of vector and returns the updated vector.
    func SetElem{N, esize}(vector : bits(N),
                          n : integer,
                          elem : bits(esize)) => bits(N)
    begin
        assert n IN {0..(N DIV esize)-1};
        var result : bits(N) = vector;
        result[(n * esize) +: esize] = elem;
        return result;
    end;

</div>
