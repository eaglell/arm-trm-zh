##### ​J1.4.332 FPDotAdd

##### J1.4.332 FPDotAdd

<div>

    // FPDotAdd()
    // ==========
    // Half-precision 2-way dot-product and add to single-precision.
    func FPDotAdd(addend : bits(32), op1_a : bits(16), op1_b : bits(16),
                  op2_a : bits(16), op2_b : bits(16), fpcr : FPCR_Type) => bits(32)
    begin
        var prod : bits(32);
        let isbfloat16 : boolean = FALSE;
        let fpexc : boolean      = TRUE;     // Generate floating-point exceptions
        prod = FPDot(op1_a, op1_b, op2_a, op2_b, fpcr, isbfloat16, fpexc);
        let result : bits(32) = FPAdd{32}(addend, prod, fpcr, fpexc);
        return result;
    end;

</div>
