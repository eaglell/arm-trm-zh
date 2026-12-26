##### ​J1.3.73 DecodeRegShift

##### J1.3.73 DecodeRegShift

<div>

    // DecodeRegShift()
    // ================
    func DecodeRegShift(srtype : bits(2)) => SRType
    begin
        var shift_t : SRType;
        case srtype of
            when ‘00’ => shift_t = SRType_LSL;
            when ‘01’ => shift_t = SRType_LSR;
            when ‘10’ => shift_t = SRType_ASR;
            when ‘11’ => shift_t = SRType_ROR;
        end;
        return shift_t;
    end;

</div>
