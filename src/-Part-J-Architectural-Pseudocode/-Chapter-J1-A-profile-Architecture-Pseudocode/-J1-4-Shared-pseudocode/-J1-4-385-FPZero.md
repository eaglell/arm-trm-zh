##### ​J1.4.385 FPZero

##### J1.4.385 FPZero

<div>

    // FPZero()
    // ========
    func FPZero{N}(sign : bit) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let E : integer{}  = (if N == 16 then 5 else (if N == 32 then 8 else 11));
        let F : integer{}  = N - (E + 1);
        let exp : bits(E)  = Zeros{E};
        let frac : bits(F) = Zeros{F};
        let result : bits((F + E) + 1) = sign :: exp :: frac;
        return result;
    end;

</div>
