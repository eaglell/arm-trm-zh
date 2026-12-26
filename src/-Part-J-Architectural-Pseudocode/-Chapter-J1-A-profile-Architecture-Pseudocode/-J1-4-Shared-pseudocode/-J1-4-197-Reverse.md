##### ​J1.4.197 Reverse

##### J1.4.197 Reverse

<div>

    // Reverse()
    // =========
    // Reverse subwords of M bits in an N-bit word
    pure func Reverse{N}(word : bits(N), M : integer) => bits(N)
    begin
        assert N MOD M == 0;
        var result : bits(N);
        let swsize : integer{} = M as integer{1..N};
        let sw : integer = N DIV swsize;
        for s = 0 to sw-1 do
            result[(((sw - 1) - s) * swsize) +: swsize] = word[(s * swsize) +: swsize];
        end;
        return result;
    end;

</div>
