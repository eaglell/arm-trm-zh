##### ​J1.4.723 UnsignedRSqrtEstimate

##### J1.4.723 UnsignedRSqrtEstimate

<div>

    // UnsignedRSqrtEstimate()
    // =======================
    func UnsignedRSqrtEstimate{N}(operand : bits(N)) => bits(N)
    begin
        assert N == 32;
        var result : bits(N);
        if operand[N-1:N-2] == ‘00’ then  // Operands <= 0x3FFFFFFF produce 0xFFFFFFFF
            result = Ones{N};
        else
            // input is in the range 0x40000000 .. 0xffffffff representing [0.25 .. 1.0)
            // estimate is in the range 256 .. 511 representing [1.0 .. 2.0)
            let increasedprecision : boolean = FALSE;
            let estimate : integer = RecipSqrtEstimate(UInt(operand[31:23]), increasedprecision);
            // result is in the range 0x80000000 .. 0xff800000 representing [1.0 .. 2.0)
            result = estimate[8:0] :: Zeros{N-9};
        end;
        return result;
    end;

</div>
