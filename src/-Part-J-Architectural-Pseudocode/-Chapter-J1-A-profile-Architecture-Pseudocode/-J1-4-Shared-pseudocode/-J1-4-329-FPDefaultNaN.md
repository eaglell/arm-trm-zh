##### ​J1.4.329 FPDefaultNaN

##### J1.4.329 FPDefaultNaN

<div>

    // FPDefaultNaN()
    // ==============
    func FPDefaultNaN{N}(fpcr : FPCR_Type) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let E : integer{} = (if N == 16 then 5 else (if N == 32 then 8 else 11));
        let F : integer{} = N - (E + 1);
        let sign : bit = if IsFeatureImplemented(FEAT_AFP) && !UsingAArch32() then fpcr.AH else ‘0’;
        let exp : bits(E)  = Ones{E};
        let frac : bits(F) = ‘1’::Zeros{F-1};
        return sign :: exp :: frac;
    end;

</div>
