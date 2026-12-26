##### ​J1.3.70 A32ExpandImm

##### J1.3.70 A32ExpandImm

<div>

    // A32ExpandImm()
    // ==============
    func A32ExpandImm(imm12 : bits(12)) => bits(32)
    begin
        // PSTATE.C argument to following function call does not affect the imm32 result.
        let (imm32, -) : (bits(32), bit) = A32ExpandImm_C(imm12, PSTATE.C);
        return imm32;
    end;

</div>
