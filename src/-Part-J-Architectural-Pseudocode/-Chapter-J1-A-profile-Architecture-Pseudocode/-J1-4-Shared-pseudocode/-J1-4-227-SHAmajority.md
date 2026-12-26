##### ​J1.4.227 SHAmajority

##### J1.4.227 SHAmajority

<div>

    // SHAmajority()
    // =============
    func SHAmajority{N}(x : bits(N), y : bits(N), z : bits(N)) => bits(N)
    begin
        assert N IN {32, 64};
        return ((x AND y) OR ((x OR y) AND z));
    end;

</div>
