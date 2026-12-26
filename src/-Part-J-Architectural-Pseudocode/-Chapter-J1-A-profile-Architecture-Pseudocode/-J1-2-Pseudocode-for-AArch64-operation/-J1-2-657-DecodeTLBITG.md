##### ​J1.2.657 DecodeTLBITG

##### J1.2.657 DecodeTLBITG

<div>

    // DecodeTLBITG()
    // ==============
    // Decode translation granule size in TLBI range instructions
    func DecodeTLBITG(tg : bits(2)) => TGx
    begin
        case tg of
            when ‘01’ => return TGx_4KB;
            when ‘10’ => return TGx_16KB;
            when ‘11’ => return TGx_64KB;
        end;
    end;

</div>
