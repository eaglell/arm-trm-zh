##### ​J1.3.72 DecodeImmShift

##### J1.3.72 DecodeImmShift

<div>

    // DecodeImmShift()
    // ================
    func DecodeImmShift(srtype : bits(2), imm5 : bits(5)) => (SRType, integer{0..32})
    begin
        var shift_t : SRType;
        var shift_n : integer{0..32};
        case srtype of
            when ‘00’ =>
                shift_t = SRType_LSL;
                shift_n = UInt(imm5);
            when ‘01’ =>
                shift_t = SRType_LSR;
                shift_n = if imm5 == ‘00000’ then 32 else UInt(imm5);
            when ‘10’ =>
                shift_t = SRType_ASR;
                shift_n = if imm5 == ‘00000’ then 32 else UInt(imm5);
            when ‘11’ where imm5 == ‘00000’ =>
                shift_t = SRType_RRX;
                shift_n = 1;
            when ‘11’ where imm5 != ‘00000’ =>
                shift_t = SRType_ROR;
                shift_n = UInt(imm5);
        end;
        return (shift_t, shift_n);
    end;

</div>
