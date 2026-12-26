##### ​J1.4.859 TGxGranuleBits

##### J1.4.859 TGxGranuleBits

<div>

    // TGxGranuleBits()
    // ================
    // Retrieve the address size, in bits, of a granule
    pure func TGxGranuleBits(tgx : TGx) => AddressSize
    begin
        case tgx of
            when TGx_4KB  => return 12;
            when TGx_16KB => return 14;
            when TGx_64KB => return 16;
        end;
    end;

</div>
