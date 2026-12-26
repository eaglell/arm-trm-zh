##### ​J1.4.304 FP8Infinity

##### J1.4.304 FP8Infinity

<div>

    // FP8Infinity()
    // =============
    func FP8Infinity{N}(fp8type : FP8Type, sign : bit) => bits(N)
    begin
        assert N == 8;
        assert fp8type IN {FP8Type_OFP8_E5M2, FP8Type_OFP8_E4M3};
        let E : integer{} = if fp8type == FP8Type_OFP8_E4M3 then 4 else 5;
        let F : integer{} = N - (E + 1);
        var exp : bits(E);
        var frac : bits(F);
        case fp8type of
            when FP8Type_OFP8_E4M3 =>
                exp  = Ones{E};
                frac = Ones{F};
            when FP8Type_OFP8_E5M2 =>
                exp  = Ones{E};
                frac = Zeros{F};
        end;
        return sign :: exp :: frac;
    end;

</div>
