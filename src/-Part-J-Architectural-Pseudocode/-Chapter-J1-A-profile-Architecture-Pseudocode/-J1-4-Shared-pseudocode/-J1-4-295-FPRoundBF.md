##### ​J1.4.295 FPRoundBF

##### J1.4.295 FPRoundBF

<div>

    // FPRoundBF()
    // ===========
    // Converts a real number OP into a BFloat16 value using the supplied
    // rounding mode RMODE. The ‘fpexc’ argument controls the generation of
    // floating-point exceptions.
    func FPRoundBF{N}(op : real, fpcr : FPCR_Type, rounding : FPRounding, fpexc : boolean) => bits(N)
    begin
        assert N == 32;
        let isbfloat16 : boolean = TRUE;
        return FPRoundBase{N}(op, fpcr, rounding, isbfloat16, fpexc);
    end;

</div>
