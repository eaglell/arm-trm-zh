##### ​J1.3.71 A32ExpandImm_C

##### J1.3.71 A32ExpandImm_C

<div>

    // A32ExpandImm_C()
    // ================
    func A32ExpandImm_C(imm12 : bits(12), carry_in : bit) => (bits(32), bit)
    begin
        let unrotated_value : bits(32) = ZeroExtend{32}(imm12[7:0]);
        let (imm32, carry_out) : (bits(32), bit) = Shift_C{32}(unrotated_value, SRType_ROR,
                                                               2*UInt(imm12[11:8]), carry_in);
        return (imm32, carry_out);
    end;

</div>
