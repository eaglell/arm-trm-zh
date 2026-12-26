##### ​J1.4.366 FPRoundCV

##### J1.4.366 FPRoundCV

<div>

    // FPRoundCV()
    // ===========
    // Used for FP to FP conversion instructions.
    // For half-precision data ignores FZ16 and observes AHP.
    func FPRoundCV{N}(op : real, fpcr_in : FPCR_Type, rounding : FPRounding) => bits(N)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.FZ16 = ‘0’;
        let fpexc : boolean = TRUE;    // Generate floating-point exceptions
        let isbfloat16 : boolean = FALSE;
        return FPRoundBase{N}(op, fpcr, rounding, isbfloat16, fpexc);
    end;

</div>
