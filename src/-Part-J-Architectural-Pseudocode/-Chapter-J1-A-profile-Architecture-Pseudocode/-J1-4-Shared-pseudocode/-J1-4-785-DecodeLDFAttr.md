##### ​J1.4.785 DecodeLDFAttr

##### J1.4.785 DecodeLDFAttr

<div>

    // DecodeLDFAttr()
    // ===============
    // Decode memory attributes using LDF (Long Descriptor Format) mapping
    readonly func DecodeLDFAttr(attr : bits(4)) => MemAttrHints
    begin
        var ldfattr : MemAttrHints;
        if attr == ‘x0xx’ then
            ldfattr.attrs = MemAttr_WT; // Write-through
        elsif attr == ‘0100’ then
            ldfattr.attrs = MemAttr_NC; // Non-cacheable
        elsif attr == ‘x1xx’ then
            ldfattr.attrs = MemAttr_WB; // Write-back
        else
            unreachable;
        end;
        // Allocation hints are applicable only to cacheable memory.
        if ldfattr.attrs != MemAttr_NC then
            case attr[1:0] of
                when ‘00’ => ldfattr.hints = MemHint_No;  // No allocation hints
                when ‘01’ => ldfattr.hints = MemHint_WA;  // Write-allocate
                when ‘10’ => ldfattr.hints = MemHint_RA;  // Read-allocate
                when ‘11’ => ldfattr.hints = MemHint_RWA; // Read/Write allocate
            end;
        end;
        // The Transient hint applies only to cacheable memory with some allocation hints.
        if ldfattr.attrs != MemAttr_NC && ldfattr.hints != MemHint_No then
            ldfattr.transient = attr[3] == ‘0’;
        end;
        return ldfattr;
    end;

</div>
