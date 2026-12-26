##### ​J1.4.346 FPMulAdd_ZA

##### J1.4.346 FPMulAdd_ZA

<div>

    // FPMulAdd_ZA()
    // =============
    // Calculates addend + op1*op2 with a single rounding for SME ZA-targeting
    // instructions.
    func FPMulAdd_ZA{N}(addend : bits(N), op1 : bits(N), op2 : bits(N), fpcr_in : FPCR_Type) => bits(N)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        let fpexc : boolean  = FALSE; // Do not generate floating-point exceptions
        fpcr.DN = ‘1’;                // Generate default NaN values
        return FPMulAdd{N}(addend, op1, op2, fpcr, fpexc);
    end;

</div>
