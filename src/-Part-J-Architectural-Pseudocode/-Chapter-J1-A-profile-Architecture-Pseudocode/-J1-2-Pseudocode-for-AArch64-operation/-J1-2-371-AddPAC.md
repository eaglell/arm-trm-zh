##### ​J1.2.371 AddPAC

##### J1.2.371 AddPAC

<div>

    // AddPAC()
    // ========
    // Calculates the pointer authentication code for a 64-bit quantity and then
    // inserts that into pointer authentication code field of that 64-bit quantity.
    func AddPAC(ptr : bits(64), modifier : bits(64), K : bits(128), data : boolean) => bits(64)
    begin
        let use_modifier2 : boolean = FALSE;
        return InsertPAC(ptr, modifier, Zeros{64}, use_modifier2, K, data);
    end;

</div>
