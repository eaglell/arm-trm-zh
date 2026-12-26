##### ​J1.4.780 PAREncodeShareability

##### J1.4.780 PAREncodeShareability

<div>

    // PAREncodeShareability()
    // =======================
    // Derive 64-bit PAR SH field.
    func PAREncodeShareability(memattrs : MemoryAttributes) => bits(2)
    begin
        if (memattrs.memtype == MemType_Device ||
                (memattrs.inner.attrs == MemAttr_NC &&
                 memattrs.outer.attrs == MemAttr_NC)) then
            // Force Outer-Shareable on Device and Normal Non-Cacheable memory
            return ‘10’;
        end;
        case memattrs.shareability of
            when Shareability_NSH => return ‘00’;
            when Shareability_ISH => return ‘11’;
            when Shareability_OSH => return ‘10’;
        end;
    end;

</div>
