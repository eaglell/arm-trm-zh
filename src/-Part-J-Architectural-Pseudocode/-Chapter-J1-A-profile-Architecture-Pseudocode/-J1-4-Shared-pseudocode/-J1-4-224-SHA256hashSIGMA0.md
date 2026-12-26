##### ​J1.4.224 SHA256hashSIGMA0

##### J1.4.224 SHA256hashSIGMA0

<div>

    // SHA256hashSIGMA0()
    // ==================
    func SHA256hashSIGMA0(x : bits(32)) => bits(32)
    begin
        return ROR(x, 2) XOR ROR(x, 13) XOR ROR(x, 22);
    end;

</div>
