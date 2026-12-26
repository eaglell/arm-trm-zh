##### ​J1.4.317 FPAdd_ZA

##### J1.4.317 FPAdd_ZA

<div>

    // FPAdd_ZA()
    // ==========
    // Calculates op1+op2 for SME2 ZA-targeting instructions.
    func FPAdd_ZA{N}(op1 : bits(N), op2 : bits(N), fpcr_in : FPCR_Type) => bits(N)
    begin
        var fpcr : FPCR_Type = fpcr_in;
        let fpexc : boolean = FALSE; // Do not generate floating-point exceptions
        fpcr.DN = ‘1’;               // Generate default NaN values
        return FPAdd{N}(op1, op2, fpcr, fpexc);
    end;

</div>
