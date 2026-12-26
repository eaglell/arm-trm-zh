##### ​J1.2.551 ResetSVERegisters

##### J1.2.551 ResetSVERegisters

<div>

    // ResetSVERegisters()
    // ===================
    func ResetSVERegisters()
    begin
        for n = 0 to 31 do
            _Z[[n]] = ARBITRARY : bits(MAX_VL);
        end;
        for n = 0 to 15 do
            _P[[n]] = ARBITRARY : bits(MAX_PL);
        end;
        _FFR = ARBITRARY : bits(MAX_PL);
    end;

</div>
