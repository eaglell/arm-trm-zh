##### ​J1.2.665 TGBits

##### J1.2.665 TGBits

<div>

    // TGBits()
    // ========
    // Return the number of least-significant address bits within a single Translation Granule.
    func TGBits(tg : bits(2)) => AddressSize
    begin
        case tg of
            when ‘01’ => return 12; // 4KB
            when ‘10’ => return 14; // 16KB
            when ‘11’ => return 16; // 64KB
            otherwise => unreachable;
        end;
    end;

</div>
