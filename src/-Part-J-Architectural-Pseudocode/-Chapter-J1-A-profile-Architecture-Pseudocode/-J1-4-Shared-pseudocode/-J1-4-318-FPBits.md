##### ​J1.4.318 FPBits

##### J1.4.318 FPBits

<div>

    // FPBits()
    // ========
    // Returns the number of fraction bits and the minimum exponent.
    func FPBits(N : integer, isbfloat16 : boolean) => FPBitsType
    begin
        var F : FPFracBits;
        var minimum_exp : integer;
        if N == 16 then
            minimum_exp = -14;
            F = 10;
        elsif N == 32 && isbfloat16 then
            minimum_exp = -126;
            F = 7;
        elsif N == 32 then
            minimum_exp = -126;
            F = 23;
        else  // N == 64
            minimum_exp = -1022;
            F = 52;
        end;
        return (F, minimum_exp);
    end;

</div>
