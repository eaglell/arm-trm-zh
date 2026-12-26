##### ​J1.2.493 BitDeposit

##### J1.2.493 BitDeposit

<div>

    // BitDeposit()
    // ============
    // Deposit the least significant bits from DATA into result positions
    // selected by nonzero bits in MASK, setting other result bits to zero.
    func BitDeposit{N}(data : bits(N), mask : bits(N)) => bits(N)
    begin
        var res : bits(N) = Zeros{N};
        var db : integer = 0;
        for rb = 0 to N-1 do
            if mask[rb] == ‘1’ then
                res[rb] = data[db];
                db      = db + 1;
            end;
        end;
        return res;
    end;

</div>
