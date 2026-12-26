##### ​J1.2.519 FPPointFive

##### J1.2.519 FPPointFive

<div>

    // FPPointFive()
    // =============
    func FPPointFive{N}(sign : bit) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let E : integer{}  = (if N == 16 then 5 else (if N == 32 then 8 else 11));
        let F : integer{}  = N - (E + 1);
        let exp : bits(E)  = ‘0’::Ones{E-2}::‘0’;
        let frac : bits(F) = Zeros{F};
        return sign :: exp :: frac;
    end;

</div>
