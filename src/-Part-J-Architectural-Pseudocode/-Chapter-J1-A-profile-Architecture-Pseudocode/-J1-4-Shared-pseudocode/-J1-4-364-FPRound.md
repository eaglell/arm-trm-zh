##### ​J1.4.364 FPRound

##### J1.4.364 FPRound

<div>

    // FPRound()
    // =========
    // Generic conversion from precise, unbounded real data type to IEEE format.
    func FPRound{N}(op : real, fpcr : FPCR_Type) => bits(N)
    begin
        return FPRound{N}(op, fpcr, FPRoundingMode(fpcr));
    end;
    // FPRound()
    // =========
    // For directed FP conversion, includes an explicit ‘rounding’ argument.
    func FPRound{N}(op : real, fpcr_in : FPCR_Type, rounding : FPRounding) => bits(N)
    begin
        let fpexc : boolean = TRUE;    // Generate floating-point exceptions
        return FPRound{N}(op, fpcr_in, rounding, fpexc);
    end;
    // FPRound()
    // =========
    // For AltFP, includes an explicit FPEXC argument to disable exception
    // generation and switches off Arm alternate half-precision mode.
    func FPRound{N}(op : real, fpcr_in : FPCR_Type, rounding : FPRounding, fpexc : boolean) => bits(N)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.AHP = ‘0’;
        let isbfloat16 : boolean = FALSE;
        return FPRoundBase{N}(op, fpcr, rounding, isbfloat16, fpexc);
    end;

</div>
