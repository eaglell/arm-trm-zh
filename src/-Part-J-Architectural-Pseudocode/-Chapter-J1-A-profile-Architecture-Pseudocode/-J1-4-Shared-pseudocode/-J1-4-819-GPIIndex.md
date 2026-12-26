##### ​J1.4.819 GPIIndex

##### J1.4.819 GPIIndex

<div>

    // GPIIndex()
    // ==========
    func GPIIndex(pa : bits(NUM_PABITS)) => integer
    begin
        case DecodePGS(GPCCR_EL3().PGS) of
            when PGS_4KB  => return UInt(pa[15:12]);
            when PGS_16KB => return UInt(pa[17:14]);
            when PGS_64KB => return UInt(pa[19:16]);
            otherwise     => unreachable;
        end;
    end;

</div>
