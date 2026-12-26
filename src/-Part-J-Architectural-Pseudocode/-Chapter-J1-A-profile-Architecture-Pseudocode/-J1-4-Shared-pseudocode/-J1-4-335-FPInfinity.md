##### ​J1.4.335 FPInfinity

##### J1.4.335 FPInfinity

<div>

    // FPInfinity()
    // ============
    func FPInfinity{N}(sign : bit) => bits(N)
    begin
        assert N IN {16, 32, 64};
        let E : integer{}  = (if N == 16 then 5 else (if N == 32 then 8 else 11));
        let F : integer{}  = N - (E + 1);
        let exp : bits(E)  = Ones{E};
        let frac : bits(F) = Zeros{F};
        return sign :: exp :: frac;
    end;

</div>
