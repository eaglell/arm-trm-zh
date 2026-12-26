##### ​J1.4.333 FPDotAdd_ZA

##### J1.4.333 FPDotAdd_ZA

<div>

    // FPDotAdd_ZA()
    // =============
    // Half-precision 2-way dot-product and add to single-precision
    // for SME ZA-targeting instructions.
    func FPDotAdd_ZA(addend : bits(32), op1_a : bits(16), op1_b : bits(16),
                     op2_a : bits(16), op2_b : bits(16), fpcr_in : FPCR_Type) => bits(32)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        var prod : bits(32);
        let isbfloat16 : boolean = FALSE;
        let fpexc : boolean      = FALSE; // Do not generate floating-point exceptions
        fpcr.DN = ‘1’;                    // Generate default NaN values
        prod = FPDot(op1_a, op1_b, op2_a, op2_b, fpcr, isbfloat16, fpexc);
        let result : bits(32) = FPAdd{32}(addend, prod, fpcr, fpexc);
        return result;
    end;

</div>
