##### ​J1.4.311 FP8Zero

##### J1.4.311 FP8Zero

<div>

    // FP8Zero()
    // =========
    func FP8Zero{N}(fp8type : FP8Type, sign : bit) => bits(N)
    begin
        assert N == 8;
        assert fp8type IN {FP8Type_OFP8_E5M2, FP8Type_OFP8_E4M3};
        let E : integer{} = if fp8type == FP8Type_OFP8_E4M3 then 4 else 5;
        let F : integer{} = N - (E + 1);
        return sign :: Zeros{E} :: Zeros{F};
    end;

</div>
