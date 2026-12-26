##### ​J1.2.396 ComputePAC2QARMA

##### J1.2.396 ComputePAC2QARMA

<div>

    // ComputePAC2QARMA()
    // ==================
    func ComputePAC2QARMA(data : bits(64),
                          modifier1 : bits(64),
                          modifier2 : bits(64),
                          key0 : bits(64),
                          key1 : bits(64),
                          isqarma3 : boolean) => bits(64)
    begin
        let concat_modifiers : bits(64) = modifier2[36:5]::modifier1[35:4];
        return ComputePACQARMA(data, concat_modifiers, key0, key1, isqarma3);
    end;

</div>
