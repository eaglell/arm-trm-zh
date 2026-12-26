##### ​J1.4.830 GPTLevel1Index

##### J1.4.830 GPTLevel1Index

<div>

    // GPTLevel1Index()
    // ================
    // Compute the level 1 index based on input PA.
    func GPTLevel1Index(pa : bits(NUM_PABITS)) => integer
    begin
        // Input address and index bounds
        let l0sz : integer{} = GPTL0Size() as integer{30..39};
        case DecodePGS(GPCCR_EL3().PGS) of
            when PGS_4KB  => return UInt(pa[l0sz-1:16]);
            when PGS_16KB => return UInt(pa[l0sz-1:18]);
            when PGS_64KB => return UInt(pa[l0sz-1:20]);
            otherwise     => unreachable;
        end;
    end;

</div>
