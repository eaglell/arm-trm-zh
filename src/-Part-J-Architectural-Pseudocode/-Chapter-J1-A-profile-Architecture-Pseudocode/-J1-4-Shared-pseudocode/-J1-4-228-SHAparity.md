##### ​J1.4.228 SHAparity

##### J1.4.228 SHAparity

<div>

    // SHAparity()
    // ===========
    func SHAparity(x : bits(32), y : bits(32), z : bits(32)) => bits(32)
    begin
        return (x XOR y XOR z);
    end;

</div>
