##### ​J1.3.201 AArch32_PAROuterAttrs

##### J1.3.201 AArch32_PAROuterAttrs

<div>

    // AArch32_PAROuterAttrs()
    // =======================
    // Convert orthogonal attributes and hints to 32-bit PAR Outer field.
    func AArch32_PAROuterAttrs(memattrs : MemoryAttributes) => bits(2)
    begin
        var result : bits(2);
        if memattrs.memtype == MemType_Device then
            result = ARBITRARY : bits(2);
        else
            let outer : MemAttrHints = memattrs.outer;
            if outer.attrs == MemAttr_NC then
                result = ‘00’; // Non-cacheable
            elsif outer.attrs == MemAttr_WB && outer.hints[0] == ‘1’ then
                result = ‘01’; // Write-Back, Write-Allocate
            elsif outer.attrs == MemAttr_WT && outer.hints[0] == ‘0’ then
                result = ‘10’; // Write-Through, no Write-Allocate
            elsif outer.attrs == MemAttr_WB && outer.hints[0] == ‘0’ then
                result = ‘11’; // Write-Back, no Write-Allocate
            end;
        end;
        return result;
    end;

</div>
