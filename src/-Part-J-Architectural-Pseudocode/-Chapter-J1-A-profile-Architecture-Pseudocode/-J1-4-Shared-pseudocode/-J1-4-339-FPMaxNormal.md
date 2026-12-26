##### ​J1.4.339 FPMaxNormal

##### J1.4.339 FPMaxNormal

<div>

    // FPMaxNormal()
    // =============
    func FPMaxNormal{N}(sign : bit) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let E : integer{}  = (if N == 16 then 5 else (if N == 32 then 8 else 11));
        let F : integer{}  = N - (E + 1);
        let exp : bits(E)  = Ones{E-1}::‘0’;
        let frac : bits(F) = Ones{F};
        return sign :: exp :: frac;
    end;

</div>
