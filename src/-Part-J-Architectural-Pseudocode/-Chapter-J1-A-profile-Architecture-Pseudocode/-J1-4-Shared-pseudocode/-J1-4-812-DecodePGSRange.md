##### ​J1.4.812 DecodePGSRange

##### J1.4.812 DecodePGSRange

<div>

    // DecodePGSRange()
    // ================
    pure func DecodePGSRange(pgs : PGSe) => AddressSize
    begin
        case pgs of
            when PGS_4KB  => return GPTRange_4KB;
            when PGS_16KB => return GPTRange_16KB;
            when PGS_64KB => return GPTRange_64KB;
            otherwise     => unreachable;
        end;
    end;

</div>
