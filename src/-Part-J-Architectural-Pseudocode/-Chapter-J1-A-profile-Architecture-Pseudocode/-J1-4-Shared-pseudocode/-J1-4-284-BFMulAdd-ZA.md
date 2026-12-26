##### ​J1.4.284 BFMulAdd_ZA

##### J1.4.284 BFMulAdd_ZA

<div>

    // BFMulAdd_ZA()
    // =============
    // Non-widening BFloat16 fused multiply-add used by SME2 ZA-targeting instructions.
    func BFMulAdd_ZA(addend : bits(16), op1 : bits(16), op2 : bits(16), fpcr_in : FPCR_Type) => bits(16)
    begin
        let fpexc : boolean  = FALSE;
        var fpcr : FPCR_Type = fpcr_in;
        fpcr.DN = ‘1’;          // Generate default NaN values
        return BFMulAdd(addend, op1, op2, fpcr, fpexc);
    end;

</div>
