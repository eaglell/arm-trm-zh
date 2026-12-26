##### ​J1.2.460 DecodeShift

##### J1.2.460 DecodeShift

<div>

    // DecodeShift()
    // =============
    // Decode shift encodings
    func DecodeShift(op : bits(2)) => ShiftType
    begin
        case op of
            when ‘00’ => return ShiftType_LSL;
            when ‘01’ => return ShiftType_LSR;
            when ‘10’ => return ShiftType_ASR;
            when ‘11’ => return ShiftType_ROR;
        end;
    end;

</div>
