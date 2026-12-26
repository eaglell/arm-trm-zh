##### ​J1.4.828 GPTLevel0Index

##### J1.4.828 GPTLevel0Index

<div>

    // GPTLevel0Index()
    // ================
    // Compute the level 0 index based on input PA.
    func GPTLevel0Index(pa : bits(NUM_PABITS)) => integer
    begin
        // Input address and index bounds
        let pps : integer{} = DecodePPS();
        let l0sz : integer{} = GPTL0Size();
        if pps <= l0sz then
            return 0;
        end;
        let width : integer{} = (pps - l0sz) as integer{1..61};
        return UInt(pa[l0sz +: width]);
    end;

</div>
