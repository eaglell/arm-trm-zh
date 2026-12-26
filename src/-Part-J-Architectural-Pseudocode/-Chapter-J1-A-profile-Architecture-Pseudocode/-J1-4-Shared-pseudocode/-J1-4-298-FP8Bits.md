##### ​J1.4.298 FP8Bits

##### J1.4.298 FP8Bits

<div>

    // FP8Bits()
    // =========
    // Returns the number of fraction bits and the minimum exponent.
    func FP8Bits(fp8type : FP8Type) => FPBitsType
    begin
        var minimum_exp : integer;
        var F : integer{2..3};
        if fp8type == FP8Type_OFP8_E4M3 then
            minimum_exp = -6;
            F = 3;
        else  // fp8type == FP8Type_OFP8_E5M2
            minimum_exp = -14;
            F = 2;
        end;
        return (F, minimum_exp);
    end;

</div>
