##### ​J1.4.283 BFMulAddH_ZA

##### J1.4.283 BFMulAddH_ZA

<div>

    // BFMulAddH_ZA()
    // ==============
    // Used by SME2 ZA-targeting BFMLAL and BFMLSL instructions.
    func BFMulAddH_ZA(addend : bits(32), op1 : bits(16), op2 : bits(16), fpcr : FPCR_Type) => bits(32)
    begin
        let value1 : bits(32) = op1 :: Zeros{16};
        let value2 : bits(32) = op2 :: Zeros{16};
        return FPMulAdd_ZA{32}(addend, value1, value2, fpcr);
    end;

</div>
