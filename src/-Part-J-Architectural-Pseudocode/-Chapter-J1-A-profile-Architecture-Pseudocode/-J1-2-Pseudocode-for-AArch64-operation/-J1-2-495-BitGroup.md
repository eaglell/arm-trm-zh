##### ​J1.2.495 BitGroup

##### J1.2.495 BitGroup

<div>

    // BitGroup()
    // ==========
    // Extract and pack DATA bits selected by the nonzero bits in MASK into
    // the least significant result bits, and pack unselected bits into the
    // most significant result bits.
    func BitGroup{N}(data : bits(N), mask : bits(N)) => bits(N)
    begin
        var res : bits(N);
        var rb : integer = 0;
        // compress masked bits to right
        for db = 0 to N-1 do
            if mask[db] == ‘1’ then
                res[rb] = data[db];
                rb      = rb + 1;
            end;
        end;
        // compress unmasked bits to left
        for db = 0 to N-1 do
            if mask[db] == ‘0’ then
                res[rb] = data[db];
                rb      = rb + 1;
            end;
        end;
        return res;
    end;

</div>
