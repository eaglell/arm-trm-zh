##### ​J1.4.786 DecodeSDFAttr

##### J1.4.786 DecodeSDFAttr

<div>

    // DecodeSDFAttr()
    // ===============
    // Decode memory attributes using SDF (Short Descriptor Format) mapping
    func DecodeSDFAttr(rgn : bits(2)) => MemAttrHints
    begin
        var sdfattr : MemAttrHints;
        case rgn of
            when ‘00’ =>                   // Non-cacheable (no allocate)
                sdfattr.attrs = MemAttr_NC;
            when ‘01’ =>                   // Write-back, Read and Write allocate
                sdfattr.attrs = MemAttr_WB;
                sdfattr.hints = MemHint_RWA;
            when ‘10’ =>                   // Write-through, Read allocate
                sdfattr.attrs = MemAttr_WT;
                sdfattr.hints = MemHint_RA;
            when ‘11’ =>                   // Write-back, Read allocate
                sdfattr.attrs = MemAttr_WB;
                sdfattr.hints = MemHint_RA;
        end;
        sdfattr.transient = FALSE;
        return sdfattr;
    end;

</div>
