##### ​J1.2.372 AddPAC2

##### J1.2.372 AddPAC2

<div>

    // AddPAC2()
    // =========
    // Calculates the pointer authentication code for a 64-bit quantity and then
    // inserts that into pointer authentication code field of that 64-bit quantity.
    func AddPAC2(ptr : bits(64), modifier1 : bits(64), modifier2 : bits(64),
                 K : bits(128), data : boolean) => bits(64)
    begin
        let use_modifier2 : boolean = TRUE;
        return InsertPAC(ptr, modifier1, modifier2, use_modifier2, K, data);
    end;

</div>
