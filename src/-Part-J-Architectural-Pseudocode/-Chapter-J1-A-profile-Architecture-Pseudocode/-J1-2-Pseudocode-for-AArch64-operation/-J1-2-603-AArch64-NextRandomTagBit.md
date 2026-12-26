##### ​J1.2.603 AArch64_NextRandomTagBit

##### J1.2.603 AArch64_NextRandomTagBit

<div>

    // AArch64_NextRandomTagBit()
    // ==========================
    // Generate a random bit suitable for generating a random Allocation Tag.
    func AArch64_NextRandomTagBit() => bit
    begin
        assert GCR_EL1().RRND == ‘0’;
        let lfsr : bits(16) = RGSR_EL1().RRND0.SEED[15:0];
        let top : bit = lfsr[5] XOR lfsr[3] XOR lfsr[2] XOR lfsr[0];
        RGSR_EL1().RRND0.SEED[15:0] = top::lfsr[15:1];
        return top;
    end;

</div>
