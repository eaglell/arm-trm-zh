##### ​J1.2.518 FPOne

##### J1.2.518 FPOne

<div>

    // FPOne()
    // =======
    func FPOne{N}(sign : bit) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let E : integer{}  = (if N == 16 then 5 else (if N == 32 then 8 else 11));
        let F : integer{}  = N - (E + 1);
        let exp : bits(E)  = ‘0’::Ones{E-1};
        let frac : bits(F) = Zeros{F};
        return sign :: exp :: frac;
    end;

</div>
