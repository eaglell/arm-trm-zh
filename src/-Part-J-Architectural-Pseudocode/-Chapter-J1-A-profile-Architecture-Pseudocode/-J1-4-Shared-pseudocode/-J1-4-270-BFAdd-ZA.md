##### ​J1.4.270 BFAdd_ZA

##### J1.4.270 BFAdd_ZA

<div>

    // BFAdd_ZA()
    // ==========
    // Non-widening BFloat16 addition used by SME2 ZA-targeting instructions.
    func BFAdd_ZA(op1 : bits(16), op2 : bits(16), fpcr_in : FPCR_Type) => bits(16)
    begin
        let fpexc : boolean = FALSE;
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.DN = ‘1’;          // Generate default NaN values
        return BFAdd{16}(op1, op2, fpcr, fpexc);
    end;

</div>
