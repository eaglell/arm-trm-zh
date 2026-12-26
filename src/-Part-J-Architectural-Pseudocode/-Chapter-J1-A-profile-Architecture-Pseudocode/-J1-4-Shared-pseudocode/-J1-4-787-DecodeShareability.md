##### ​J1.4.787 DecodeShareability

##### J1.4.787 DecodeShareability

<div>

    // DecodeShareability()
    // ====================
    // Decode shareability of target memory region
    readonly func DecodeShareability(sh : bits(2)) => Shareability
    begin
        case sh of
            when ‘10’ =>
                return Shareability_OSH;
            when ‘11’ =>
                return Shareability_ISH;
            when ‘00’ =>
                return Shareability_NSH;
            otherwise =>
                case ConstrainUnpredictable(Unpredictable_Shareability) of
                    when Constraint_OSH => return Shareability_OSH;
                    when Constraint_ISH => return Shareability_ISH;
                    when Constraint_NSH => return Shareability_NSH;
                end;
        end;
    end;

</div>
