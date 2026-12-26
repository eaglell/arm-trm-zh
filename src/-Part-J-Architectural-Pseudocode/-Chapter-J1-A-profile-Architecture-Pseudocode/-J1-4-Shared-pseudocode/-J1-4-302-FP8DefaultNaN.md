##### ​J1.4.302 FP8DefaultNaN

##### J1.4.302 FP8DefaultNaN

<div>

    // FP8DefaultNaN()
    // ===============
    func FP8DefaultNaN{N}(fp8type : FP8Type, fpcr : FPCR_Type) => bits(N)
    begin
        assert N == 8;
        assert fp8type IN {FP8Type_OFP8_E5M2, FP8Type_OFP8_E4M3};
        let sign : bit = if IsFeatureImplemented(FEAT_AFP) then fpcr.AH else ‘0’;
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
                frac = ‘1’::Zeros{F-1};
        end;
        return sign :: exp :: frac;
    end;

</div>
