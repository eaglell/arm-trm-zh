##### ​J1.2.494 BitExtract

##### J1.2.494 BitExtract

<div>

    // BitExtract()
    // ============
    // Extract and pack DATA bits selected by the nonzero bits in MASK into
    // the least significant result bits, setting other result bits to zero.
    func BitExtract{N}(data : bits(N), mask : bits(N)) => bits(N)
    begin
        var res : bits(N) = Zeros{N};
        var rb : integer = 0;
        for db = 0 to N-1 do
            if mask[db] == ‘1’ then
                res[rb] = data[db];
                rb      = rb + 1;
            end;
        end;
        return res;
    end;

</div>
