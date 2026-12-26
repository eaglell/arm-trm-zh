##### ​J1.4.290 BFSub_ZA

##### J1.4.290 BFSub_ZA

<div>

    // BFSub_ZA()
    // ==========
    // Non-widening BFloat16 subtraction used by SME2 ZA-targeting instructions.
    func BFSub_ZA(op1 : bits(16), op2 : bits(16), fpcr_in : FPCR_Type) => bits(16)
    begin
        let fpexc : boolean = FALSE;
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.DN = ‘1’;          // Generate default NaN values
        return BFSub(op1, op2, fpcr, fpexc);
    end;

</div>
