##### ​J1.4.226 SHAchoose

##### J1.4.226 SHAchoose

<div>

    // SHAchoose()
    // ===========
    func SHAchoose(x : bits(32), y : bits(32), z : bits(32)) => bits(32)
    begin
        return (((y XOR z) AND x) XOR z);
    end;

</div>
